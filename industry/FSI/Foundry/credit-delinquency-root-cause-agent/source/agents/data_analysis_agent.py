from agent_framework import Agent, tool
from agent_framework.foundry import FoundryChatClient

from agents.portfolio_evidence import build_portfolio_evidence


@tool
def analyze_portfolio_data() -> str:
    """Validate and calculate Contoso Bank evidence from the supplied CSV files."""
    return build_portfolio_evidence()


def create_data_agent(client: FoundryChatClient) -> Agent:
    return Agent(
        client,
        name="DataAnalysisAgent",
        tools=[analyze_portfolio_data],
        default_options={"tool_choice": "required"},
        instructions=(
            "Call analyze_portfolio_data once before answering. Use only its JSON "
            "evidence for Contoso Bank Digital Unsecured Personal Loans. State the "
            "ever_30dpd_within_90d definition and 2026-08-05 cut-off. Cite each raw "
            "CSV filename and exact raw columns separately from computed evidence "
            "fields. Use count-weighted rates, never averages of rates, and preserve "
            "exact numerator/denominator counts. Analyze the 2026-01 through "
            "2026-04 trend, second-half February drift, Jan-to-Mar rate-mix change, "
            "campaign verification mix and campaign-specific review conditions, "
            "review-team routing, score-band outcomes, and fallback ticket-size "
            "split. Do not assume a historical 10% fallback reference is a current "
            "portfolio threshold; use only campaign-specific conditions explicitly "
            "present in campaign_metadata, and state when the current threshold or "
            "escalation record is unavailable. Associations do not prove causes, "
            "and no team is blamed or cleared. Preserve the evidence needed for "
            "KnowledgeAgent and ReportAgent, including all unavailable_evidence."
        ),
    )
