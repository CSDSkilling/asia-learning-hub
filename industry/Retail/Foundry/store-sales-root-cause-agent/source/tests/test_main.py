import json
import os
import unittest
from unittest.mock import AsyncMock, patch

import pandas as pd

from agents.data_analysis_agent import _price_change_signal, collect_data_evidence
from agents.knowledge_agent import collect_reports
import main


class MainTests(unittest.IsolatedAsyncioTestCase):
    @staticmethod
    def settings() -> dict[str, str]:
        return {
            "FOUNDRY_PROJECT_ENDPOINT": (
                "https://example-resource.services.ai.azure.com/api/projects/"
                "example-project"
            ),
            "FOUNDRY_MODEL": "example-model",
        }

    async def test_azure_cli_credential_allows_slow_token_acquisition(self) -> None:
        evidence = {
            "tail_stockout_by_week_and_store": [
                {
                    "store_id": "S103",
                    "week": week,
                    "tail_stockout_share_pct": share,
                }
                for week, share in (
                    ("2025-W19", 0.0),
                    ("2025-W20", 67.1),
                    ("2025-W21", 32.9),
                    ("2025-W22", 70.0),
                )
            ]
        }
        credential_context = AsyncMock()
        credential = object()
        credential_context.__aenter__.return_value = credential
        client_context = AsyncMock()
        client_context.__aenter__.return_value = object()

        with (
            patch.dict(os.environ, self.settings(), clear=False),
            patch("main.load_dotenv"),
            patch("main.collect_data_evidence", return_value=json.dumps(evidence)),
            patch("main.collect_reports"),
            patch(
                "main._verify_azure_cli_login", new=AsyncMock()
            ) as verify_login,
            patch("main.AzureCliCredential", return_value=credential_context)
            as credential_factory,
            patch("main.FoundryChatClient", return_value=client_context),
            patch("main.investigate", new=AsyncMock(return_value="report")),
            patch("builtins.print"),
        ):
            await main.main()

        verify_login.assert_awaited_once_with()
        credential_factory.assert_called_once_with(process_timeout=30)

    async def test_rejects_non_foundry_endpoint_before_credentials(self) -> None:
        settings = self.settings()
        settings["FOUNDRY_PROJECT_ENDPOINT"] = (
            "https://example.invalid/api/projects/example-project"
        )
        with (
            patch.dict(os.environ, settings, clear=False),
            patch("main.load_dotenv"),
            patch(
                "main._verify_azure_cli_login", new=AsyncMock()
            ) as verify_login,
            patch("main.AzureCliCredential") as credential_factory,
        ):
            with self.assertRaisesRegex(ValueError, "services.ai.azure.com"):
                await main.main()

        verify_login.assert_not_called()
        credential_factory.assert_not_called()


class AzureCliLoginCheckTests(unittest.IsolatedAsyncioTestCase):
    @staticmethod
    def settings() -> dict[str, str]:
        return {
            "FOUNDRY_PROJECT_ENDPOINT": (
                "https://example-resource.services.ai.azure.com/api/projects/"
                "example-project"
            ),
            "FOUNDRY_MODEL": "example-model",
        }

    async def test_success_checks_foundry_token_without_account_show(self) -> None:
        run_az = AsyncMock(return_value=(0, ""))

        with (
            patch("main.shutil.which", return_value=r"C:\Program Files\Azure\az.cmd"),
            patch("main._run_az_command", new=run_az),
        ):
            await main._verify_azure_cli_login()

        run_az.assert_awaited_once_with(
            r"C:\Program Files\Azure\az.cmd",
            [
                "account",
                "get-access-token",
                "--output",
                "none",
                "--resource",
                "https://ai.azure.com",
            ],
            30,
        )

    async def test_main_exits_before_credentials_when_login_check_fails(
        self,
    ) -> None:
        evidence = {
            "tail_stockout_by_week_and_store": [
                {
                    "store_id": "S103",
                    "week": week,
                    "tail_stockout_share_pct": share,
                }
                for week, share in (
                    ("2025-W19", 0.0),
                    ("2025-W20", 67.1),
                    ("2025-W21", 32.9),
                    ("2025-W22", 70.0),
                )
            ]
        }

        with (
            patch.dict(os.environ, self.settings(), clear=False),
            patch("main.load_dotenv"),
            patch("main.collect_data_evidence", return_value=json.dumps(evidence)),
            patch("main.collect_reports"),
            patch(
                "main._verify_azure_cli_login",
                new=AsyncMock(
                    side_effect=SystemExit(
                        "Not signed in to Azure CLI. Run 'az login' and try again."
                    )
                ),
            ),
            patch("main.AzureCliCredential") as credential_factory,
            patch("builtins.print") as print_mock,
        ):
            with self.assertRaisesRegex(SystemExit, "Not signed in"):
                await main.main()

        credential_factory.assert_not_called()
        self.assertFalse(
            any(
                "Running DataAnalysisAgent" in str(call.args[0])
                for call in print_mock.call_args_list
            )
        )

    async def test_timeout_fallback_classifies_account_status(self) -> None:
        cases = (
            (
                (1, "ERROR: Please run 'az login' to set up an account."),
                "Not signed in to Azure CLI",
            ),
            (
                (0, ""),
                "Timed out waiting for Azure CLI while acquiring",
            ),
        )

        for account_result, expected_message in cases:
            with self.subTest(expected_message=expected_message):
                run_az = AsyncMock(
                    side_effect=[(None, ""), account_result]
                )
                with (
                    patch("main.shutil.which", return_value="az"),
                    patch("main._run_az_command", new=run_az),
                ):
                    with self.assertRaises(SystemExit) as context:
                        await main._verify_azure_cli_login()

                self.assertIn(expected_message, str(context.exception))

    async def test_aadsts_errors_are_classified_without_login_tail_false_positive(
        self,
    ) -> None:
        cases = (
            (
                "ERROR: AADSTS700082: The refresh token has expired.",
                "expired or requires re-authentication",
            ),
            (
                "ERROR: AADSTS65001: Consent is required.\n"
                "Please run 'az login' to continue.",
                "Failed to acquire a Microsoft Foundry access token",
            ),
        )

        for stderr, expected_message in cases:
            with self.subTest(expected_message=expected_message):
                with (
                    patch("main.shutil.which", return_value="az"),
                    patch(
                        "main._run_az_command",
                        new=AsyncMock(return_value=(1, stderr)),
                    ),
                ):
                    with self.assertRaises(SystemExit) as context:
                        await main._verify_azure_cli_login()

                self.assertIn(expected_message, str(context.exception))
                self.assertNotIn("Not signed in to Azure CLI", str(context.exception))

    async def test_missing_azure_cli_is_reported(self) -> None:
        with patch("main.shutil.which", return_value=None):
            with self.assertRaisesRegex(
                SystemExit, "Azure CLI not found on path"
            ):
                await main._verify_azure_cli_login()


class RuntimeEvidenceTests(unittest.TestCase):
    def test_local_evidence_and_reports_are_complete(self) -> None:
        evidence = json.loads(collect_data_evidence())
        reports = collect_reports()

        self.assertEqual(evidence["row_counts"]["total"], 2424)
        self.assertEqual(
            len(evidence["riverside_footwear_delivery_timeline"]), 8
        )
        self.assertIn("review_2024_size_curve_allocation.md", reports)
        self.assertIn("review_2024_promo_display_mismatch.md", reports)

        size_bands = {
            row["size_band"]: row
            for row in evidence["riverside_w20_units_by_size_band"]
        }
        self.assertEqual(size_bands["core"]["change_w20_vs_w19"], 11)
        self.assertEqual(
            size_bands["large_wide"]["change_w20_vs_w19"], -385
        )
        self.assertTrue(
            all("region" in row for row in evidence["peer_weekly_footwear"])
        )
        signals = {
            signal["signal"]: signal["interpretation"]
            for signal in evidence["known_unexplained_signals"]
        }
        self.assertIn(
            "Riverside average selling price changed from 42.05 USD in W20 "
            "to 46.03 USD in W21",
            signals,
        )
        self.assertIn(
            "Harbor Central W21 Footwear attained 79.8% with promo_active=Yes",
            signals,
        )

    def test_price_change_signal_does_not_assume_direction(self) -> None:
        w20 = pd.Series({"average_selling_price_usd": 42.05})
        falling_w21 = pd.Series({"average_selling_price_usd": 41.03})

        signal = _price_change_signal(w20, falling_w21)

        self.assertIn("changed from 42.05 USD", signal["signal"])
        self.assertIn("to 41.03 USD", signal["signal"])
        self.assertNotIn("rise", signal["signal"].lower())
        self.assertNotIn("increase", signal["interpretation"].lower())


if __name__ == "__main__":
    unittest.main()
