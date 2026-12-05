from collections.abc import Awaitable, Callable

from agent_framework import AgentContext, AgentResponse, agent_middleware
from agent_framework.foundry import FoundryChatClient
from agent_framework.orchestrations import SequentialBuilder

from agents import create_data_agent, create_knowledge_agent, create_report_agent

QUESTION = (
    "Why did fewer products pass their first inspection in W42 on Contoso Plant A Line 1 "
    "(Power Module), and what should we verify before choosing corrective action?"
)


def _preview(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    preview = "\n".join(lines[:3])
    if len(lines) > 3 or len(preview) > 400:
        marker = " ... [truncated]"
        preview = preview[:400 - len(marker)].rstrip() + marker
    return preview


@agent_middleware
async def _show_progress(context: AgentContext, call_next: Callable[[], Awaitable[None]]) -> None:
    names = ("DataAnalysisAgent", "KnowledgeAgent", "ReportAgent")
    name = context.agent.name
    if name is None or name not in names:
        raise RuntimeError(f"Unexpected investigation agent: {name}.")
    stage = names.index(name) + 1
    print(f"\n[{stage}/3] {name} started.", flush=True)
    await call_next()
    response = context.result
    if not isinstance(response, AgentResponse):
        raise RuntimeError(f"{name} did not return an agent response.")
    print(f"[{stage}/3] {name} completed.", flush=True)
    if name != "ReportAgent":
        preview = _preview(response.text)
        print(f"Preview:\n{preview}" if preview else "Preview unavailable: the agent returned no text.", flush=True)
    elif response.text.strip():
        print("\nFinal report:", flush=True)


async def investigate(client: FoundryChatClient) -> str:
    participants = [
        create_data_agent(client), create_knowledge_agent(client), create_report_agent(client),
    ]
    for agent in participants:
        agent.middleware = [*(agent.middleware or []), _show_progress]
    workflow = SequentialBuilder(participants=participants).build()
    outputs = (await workflow.run(QUESTION)).get_outputs()
    if len(outputs) != 1 or not isinstance(outputs[0], AgentResponse) or not outputs[0].text.strip():
        raise RuntimeError("ReportAgent did not return a non-empty investigation report.")
    return outputs[0].text
