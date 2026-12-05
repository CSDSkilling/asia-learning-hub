import io
import unittest
from collections.abc import Awaitable, Callable, Mapping, Sequence
from contextlib import redirect_stdout
from typing import Any
from unittest.mock import Mock, patch

from agent_framework import Agent, AgentContext, BaseChatClient, ChatResponse, Message, agent_middleware
from agent_framework.foundry import FoundryChatClient
from agent_framework.orchestrations import SequentialBuilder

from workflow import QUESTION, _preview, investigate


class FixtureClient(BaseChatClient):
    def __init__(self, responses: list[str | Exception]) -> None:
        super().__init__()
        self.responses = responses
        self.requests: list[tuple[str, ...]] = []
        self.on_request: Callable[[int], None] | None = None

    async def _inner_get_response(
        self, *, messages: Sequence[Message], stream: bool, options: Mapping[str, Any], **kwargs: Any,
    ) -> ChatResponse:
        if stream:
            raise AssertionError("The investigation must remain non-streaming.")
        self.requests.append(tuple(message.text for message in messages))
        if self.on_request is not None:
            self.on_request(len(self.requests))
        response = self.responses[len(self.requests) - 1]
        if isinstance(response, Exception):
            raise response
        return ChatResponse(messages=[Message("assistant", contents=[response])])


def _participants(client: FixtureClient) -> list[Agent]:
    return [Agent(client, name=name) for name in ("DataAnalysisAgent", "KnowledgeAgent", "ReportAgent")]


async def _investigate(client: FixtureClient, participants: list[Agent] | None = None) -> str:
    agents = _participants(client) if participants is None else participants
    with (
        patch("workflow.create_data_agent", return_value=agents[0]),
        patch("workflow.create_knowledge_agent", return_value=agents[1]),
        patch("workflow.create_report_agent", return_value=agents[2]),
    ):
        return await investigate(Mock(spec=FoundryChatClient))


class PreviewTests(unittest.TestCase):
    def test_preview_preserves_short_text_and_marks_truncation_within_limits(self) -> None:
        self.assertEqual(_preview("\nFirst finding.\n\nSecond finding.\n"), "First finding.\nSecond finding.")
        self.assertEqual(_preview("x" * 400), "x" * 400)
        for text in ("x" * 401, "One\nTwo\nThree\nFour", "\n".join(["x" * 200] * 3)):
            with self.subTest(text=text):
                preview = _preview(text)
                self.assertLessEqual(len(preview), 400)
                self.assertLessEqual(len(preview.splitlines()), 3)
                self.assertTrue(preview.endswith("[truncated]"))
        self.assertEqual(_preview(" \n\t"), "")


class InvestigationTests(unittest.IsolatedAsyncioTestCase):
    async def test_progress_is_live_and_preserves_full_context_and_one_final_report(self) -> None:
        responses = ["Data evidence: " + "d" * 600, "Past-case evidence: " + "k" * 600, "Complete final report."]
        baseline = FixtureClient(responses)
        result = await SequentialBuilder(participants=_participants(baseline)).build().run(QUESTION)
        client = FixtureClient(responses)
        output = io.StringIO()
        names = ("DataAnalysisAgent", "KnowledgeAgent", "ReportAgent")

        def check_progress(stage: int) -> None:
            self.assertIn(f"[{stage}/3] {names[stage - 1]} started.", output.getvalue())
            self.assertNotIn(f"[{stage}/3] {names[stage - 1]} completed.", output.getvalue())
            if stage > 1:
                self.assertIn(f"[{stage - 1}/3] {names[stage - 2]} completed.", output.getvalue())

        client.on_request = check_progress
        with redirect_stdout(output):
            report = await _investigate(client)
            self.assertNotIn(report, output.getvalue())
            print(report)
        self.assertEqual(report, result.get_outputs()[0].text)
        self.assertEqual(client.requests, baseline.requests)
        self.assertEqual(len(client.requests), 3)
        self.assertIn(responses[0], client.requests[1])
        self.assertIn(responses[1], client.requests[2])
        console = output.getvalue()
        self.assertEqual(console.count("Preview:\n"), 2)
        self.assertEqual(console.count("[truncated]"), 2)
        self.assertEqual(console.count("Final report:"), 1)
        self.assertEqual(console.count(report), 1)
        self.assertNotIn(responses[0], console)
        self.assertNotIn(responses[1], console)

    async def test_existing_agent_middleware_is_preserved(self) -> None:
        client = FixtureClient(["Data", "Knowledge", "Report"])
        participants = _participants(client)
        observed: list[str | None] = []

        @agent_middleware
        async def existing(context: AgentContext, call_next: Callable[[], Awaitable[None]]) -> None:
            observed.append(context.agent.name)
            await call_next()

        participants[0].middleware = [existing]
        with redirect_stdout(io.StringIO()):
            await _investigate(client, participants)
        self.assertEqual(observed, ["DataAnalysisAgent"])

    async def test_failed_agent_keeps_original_error_and_has_no_false_completion(self) -> None:
        error = ValueError("Fixture knowledge failure.")
        client = FixtureClient(["Data", error, "Report"])
        output = io.StringIO()
        with redirect_stdout(output), self.assertRaises(ValueError) as raised:
            await _investigate(client)
        self.assertIs(raised.exception, error)
        self.assertIn("KnowledgeAgent started.", output.getvalue())
        self.assertNotIn("KnowledgeAgent completed.", output.getvalue())
        self.assertNotIn("ReportAgent started.", output.getvalue())
        self.assertNotIn("Final report:", output.getvalue())

    async def test_empty_intermediate_response_is_explicit_not_invented(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            report = await _investigate(FixtureClient([" \n", "Knowledge", "Report"]))
        self.assertEqual(report, "Report")
        self.assertIn("Preview unavailable: the agent returned no text.", output.getvalue())

    async def test_empty_final_report_is_rejected_without_final_report_label(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output), self.assertRaisesRegex(RuntimeError, "non-empty investigation report"):
            await _investigate(FixtureClient(["Data", "Knowledge", " \n"]))
        self.assertNotIn("Final report:", output.getvalue())


if __name__ == "__main__":
    unittest.main()
