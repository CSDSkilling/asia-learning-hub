from agent_framework import AgentResponse
from agent_framework.foundry import FoundryChatClient
from agent_framework.orchestrations import SequentialBuilder

from agents import create_data_agent, create_knowledge_agent, create_report_agent

QUESTION = (
    "Why did Footwear net sales at Juniper Lane's Riverside store drop sharply "
    "in 2025-W20 and stay well below target through 2025-W22, and what should "
    "operations verify before transferring stock to Riverside or adding "
    "Riverside to the Footwear Refresh promotion?"
)


async def investigate(client: FoundryChatClient) -> str:
    workflow = SequentialBuilder(
        participants=[
            create_data_agent(client),
            create_knowledge_agent(client),
            create_report_agent(client),
        ]
    ).build()
    outputs = (await workflow.run(QUESTION)).get_outputs()
    if (
        len(outputs) != 1
        or not isinstance(outputs[0], AgentResponse)
        or not outputs[0].text.strip()
    ):
        raise RuntimeError(
            "ReportAgent did not return a non-empty retail investigation report."
        )
    return outputs[0].text
