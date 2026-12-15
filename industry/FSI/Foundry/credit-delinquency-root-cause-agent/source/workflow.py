from agent_framework import AgentResponse
from agent_framework.foundry import FoundryChatClient
from agent_framework.orchestrations import SequentialBuilder

from agents import create_data_agent, create_knowledge_agent, create_report_agent

QUESTION = (
    "Why did 90-day early delinquency (30+ DPD within 90 days) spike in the "
    "2026-03 origination vintage of Contoso Bank's Digital Unsecured Personal "
    "Loan portfolio, and what should we verify before changing underwriting rules?"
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
            "ReportAgent did not return a non-empty investigation report."
        )
    return outputs[0].text
