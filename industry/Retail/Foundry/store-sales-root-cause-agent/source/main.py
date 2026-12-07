import asyncio
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

from agent_framework.foundry import FoundryChatClient
from azure.identity.aio import AzureCliCredential
from dotenv import load_dotenv

from agents.data_analysis_agent import collect_data_evidence
from agents.knowledge_agent import collect_reports
from workflow import investigate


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
    print(
        "Local inputs checked (2,240 style x size-group records reconciled to "
        f"weekly totals for W19-W22). Riverside large/wide stockout share: {preview}.",
        flush=True,
    )
    print(
        "Running DataAnalysisAgent -> KnowledgeAgent -> ReportAgent...",
        flush=True,
    )
    async with AzureCliCredential(process_timeout=60) as credential:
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
    asyncio.run(main())
