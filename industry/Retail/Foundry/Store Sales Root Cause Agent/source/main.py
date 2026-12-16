import asyncio
import json
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit

from agent_framework.foundry import FoundryChatClient
from azure.identity.aio import AzureCliCredential
from dotenv import load_dotenv

from agents.data_analysis_agent import collect_data_evidence
from agents.knowledge_agent import collect_reports
from workflow import investigate


FOUNDRY_RESOURCE = "https://ai.azure.com"
AZ_CLI_TIMEOUT_SECONDS = 30
AZ_ACCOUNT_CHECK_TIMEOUT_SECONDS = 10
REAUTH_AADSTS_CODES = frozenset(
    {
        "aadsts50076",
        "aadsts50079",
        "aadsts50173",
        "aadsts70008",
        "aadsts700082",
        "aadsts700084",
        "aadsts70043",
    }
)


def _primary_error_line(stderr: str) -> str:
    lines = [line.strip() for line in stderr.splitlines() if line.strip()]
    return next(
        (line for line in lines if line.lower().startswith("error:")),
        lines[0] if lines else "",
    )


def _is_not_signed_in_error(stderr: str) -> bool:
    primary = _primary_error_line(stderr).lower()
    return "please run 'az login'" in primary or (
        "az login" in primary
        and (
            "setup account" in primary
            or "set up an account" in primary
            or "no subscription" in primary
        )
    )


async def _run_az_command(
    az_path: str, args: list[str], timeout: float
) -> tuple[int | None, str]:
    proc = await asyncio.create_subprocess_exec(
        az_path,
        *args,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
        stdin=asyncio.subprocess.DEVNULL,
        cwd=(os.environ.get("SYSTEMROOT") if sys.platform.startswith("win") else None),
        env={**os.environ, "AZURE_CORE_NO_COLOR": "true"},
    )

    try:
        _, stderr_b = await asyncio.wait_for(proc.communicate(), timeout)
    except TimeoutError:
        try:
            proc.kill()
        except ProcessLookupError:
            pass
        transport = getattr(proc, "_transport", None)
        if transport is not None:
            transport.close()
        try:
            await asyncio.wait_for(proc.wait(), timeout=2)
        except TimeoutError:
            pass
        await asyncio.sleep(0)
        return None, ""

    return proc.returncode, stderr_b.decode("utf-8", errors="replace")


async def _verify_azure_cli_login() -> None:
    az_path = (
        (shutil.which("az.cmd") or shutil.which("az"))
        if sys.platform.startswith("win")
        else shutil.which("az")
    )
    if az_path is None:
        raise SystemExit(
            "Azure CLI not found on path. Install Azure CLI, run 'az login', and try again."
        )

    try:
        returncode, stderr = await _run_az_command(
            az_path,
            [
                "account",
                "get-access-token",
                "--output",
                "none",
                "--resource",
                FOUNDRY_RESOURCE,
            ],
            AZ_CLI_TIMEOUT_SECONDS,
        )
    except OSError as exc:
        raise SystemExit(
            f"Failed to execute Azure CLI ({exc}). Install Azure CLI, run 'az login', and try again."
        ) from None

    if returncode == 0:
        return

    if returncode is None:
        try:
            show_rc, show_err = await _run_az_command(
                az_path,
                ["account", "show", "--output", "none"],
                AZ_ACCOUNT_CHECK_TIMEOUT_SECONDS,
            )
        except OSError:
            show_rc, show_err = None, ""

        if (
            show_rc not in (None, 0)
            and _is_not_signed_in_error(show_err)
            and "aadsts" not in show_err.lower()
        ):
            raise SystemExit("Not signed in to Azure CLI. Run 'az login' and try again.")
        if show_rc == 0:
            raise SystemExit(
                "Timed out waiting for Azure CLI while acquiring a Microsoft Foundry access token. "
                "Check your network connection or run 'az login' and try again."
            )
        raise SystemExit(
            "Timed out waiting for Azure CLI; sign-in status could not be determined. "
            "Check Azure CLI or run 'az login' and try again."
        )

    if returncode == 127 or stderr.lstrip().lower().startswith(
        "'az' is not recognized"
    ):
        raise SystemExit(
            "Azure CLI not found on path. Install Azure CLI, run 'az login', and try again."
        )

    primary_line = _primary_error_line(stderr)
    suffix = f" ({primary_line})" if primary_line else ""
    aadsts_codes = {
        match.lower()
        for match in re.findall(r"aadsts\d+", stderr, flags=re.IGNORECASE)
    }
    if aadsts_codes:
        if aadsts_codes & REAUTH_AADSTS_CODES:
            raise SystemExit(
                f"Azure CLI sign-in is expired or requires re-authentication{suffix}. "
                "Run 'az login' and try again."
            )
        raise SystemExit(
            f"Failed to acquire a Microsoft Foundry access token from Azure CLI{suffix}."
        )

    stderr_lower = stderr.lower()
    if _is_not_signed_in_error(stderr):
        raise SystemExit("Not signed in to Azure CLI. Run 'az login' and try again.")
    if "az account set" in primary_line.lower():
        raise SystemExit(
            "No default Azure CLI subscription is set. Run 'az account set' or 'az login' "
            "and try again."
        )
    if any(
        marker in stderr_lower
        for marker in ("interaction_required", "invalid_grant", "refresh token")
    ):
        raise SystemExit(
            f"Azure CLI sign-in is missing or expired{suffix}. Run 'az login' and try again."
        )
    raise SystemExit(
        f"Failed to acquire a Microsoft Foundry access token from Azure CLI{suffix}."
    )


async def main() -> None:
    load_dotenv(Path(__file__).with_name(".env"))
    settings: dict[str, str] = {}
    for name in ("FOUNDRY_PROJECT_ENDPOINT", "FOUNDRY_MODEL"):
        value = os.environ.get(name, "").strip()
        if not value or "<" in value or ">" in value:
            raise ValueError(f"Set {name} to a real value; see .env.example.")
        settings[name] = value

    endpoint = urlsplit(settings["FOUNDRY_PROJECT_ENDPOINT"])
    hostname = endpoint.hostname or ""
    if (
        endpoint.scheme != "https"
        or not endpoint.netloc
        or endpoint.username is not None
        or endpoint.password is not None
        or endpoint.port not in (None, 443)
        or endpoint.query
        or endpoint.fragment
        or re.fullmatch(
            r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.services\.ai\.azure\.com",
            hostname,
        )
        is None
        or not endpoint.path.startswith("/api/projects/")
        or len(endpoint.path.strip("/").split("/")) != 3
    ):
        raise ValueError(
            "FOUNDRY_PROJECT_ENDPOINT must be an HTTPS Foundry project endpoint "
            "on services.ai.azure.com."
        )

    evidence = json.loads(collect_data_evidence())
    collect_reports()
    stockouts = {
        row["week"]: row["tail_stockout_share_pct"]
        for row in evidence["tail_stockout_by_week_and_store"]
        if row["store_id"] == "S103"
    }
    preview = ", ".join(
        f"{week}={stockouts[week]:.1f}%" for week in ("2025-W19", "2025-W20", "2025-W21", "2025-W22")
    )
    await _verify_azure_cli_login()
    print(
        "Local inputs checked (2,240 style x size-group records reconciled to "
        f"weekly totals for W19-W22). Riverside large/wide stockout share: {preview}.",
        flush=True,
    )
    print(
        "Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...",
        flush=True,
    )
    async with AzureCliCredential(
        process_timeout=AZ_CLI_TIMEOUT_SECONDS
    ) as credential:
        async with FoundryChatClient(
            project_endpoint=settings["FOUNDRY_PROJECT_ENDPOINT"],
            model=settings["FOUNDRY_MODEL"],
            credential=credential,
            timeout=120,
            function_invocation_configuration={
                "max_iterations": 4,
                "max_consecutive_errors_per_request": 1,
            },
        ) as client:
            print(await investigate(client))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    asyncio.run(main())
