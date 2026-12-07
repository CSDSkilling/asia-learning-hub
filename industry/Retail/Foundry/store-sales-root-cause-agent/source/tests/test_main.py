import json
import os
import unittest
from unittest.mock import AsyncMock, patch

import main


class MainTests(unittest.IsolatedAsyncioTestCase):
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

        settings = {
            "FOUNDRY_PROJECT_ENDPOINT": (
                "https://money-demo-resource.services.ai.azure.com/api/projects/"
                "money-demo"
            ),
            "FOUNDRY_MODEL": "gpt-6.1-sol",
        }
        with (
            patch.dict(os.environ, settings, clear=False),
            patch("main.load_dotenv"),
            patch("main.collect_data_evidence", return_value=json.dumps(evidence)),
            patch("main.collect_reports"),
            patch("main.AzureCliCredential", return_value=credential_context)
            as credential_factory,
            patch("main.FoundryChatClient", return_value=client_context),
            patch("main.investigate", new=AsyncMock(return_value="report")),
            patch("builtins.print"),
        ):
            await main.main()

        credential_factory.assert_called_once_with(process_timeout=60)


if __name__ == "__main__":
    unittest.main()
