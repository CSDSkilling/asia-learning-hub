from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient


def create_report_agent(client: FoundryChatClient) -> Agent:
    return Agent(
        client,
        name="ReportAgent",
        instructions=(
            "Write a concise English retail investigation report for Juniper Lane "
            "Retail's Riverside S103 Footwear problem using only the preceding tool "
            "evidence and agent findings. If evidence is missing or inconsistent, "
            "report an incomplete investigation instead of inventing findings. "
            "Use these Markdown headings: Summary; Ranked hypotheses; Evidence gaps; "
            "Next checks; Who decides. Under Ranked hypotheses, use a table: Rank | "
            "Hypothesis | Evidence strength | Evidence | Validation. Use only these "
            "plain evidence-strength labels: Data supports; Partial or mixed; Not "
            "supported as primary cause. Assign the label the tool evidence supports; "
            "use Partial or mixed when supporting and counter evidence conflict. "
            "Labels are qualitative, not calibrated probabilities. Keep Summary to a "
            "short synthesis and the W19-W22 Footwear sales table. Assess stock "
            "availability, Tue/Fri delivery events, promotion coverage, W21 "
            "price/mix, DL-03, and store traffic. For each, show evidence for and "
            "against. Include Hillcrest, Harbor Central, and Pine Street where useful, "
            "with region, target attainment, and zero large/wide peer stockouts. Use the "
            "day-before/delivery-day sales and stockout contrasts under the relevant "
            "hypothesis rather than making Summary a long event log. State stockouts "
            "as X of 70 large/wide opening slots. Keep W21's 62-unit contribution "
            "separate from Riverside's average-price/mix increase and the differing "
            "peer patterns. Keep the W19-W22 gross-margin slide unresolved. State what "
            "DL-03 and traffic evidence can and cannot show without clearing or "
            "blaming any person. Cite CSV filenames and columns plus past-review "
            "filenames and sections. Recommend a physical "
            "size-by-size cycle count, lost-sale/POS check, DC picking-manifest review, "
            "and a cost/freight/shrink/mix margin bridge. Say to verify size availability "
            "before transferring stock to Riverside or adding Riverside to Footwear "
            "Refresh; do not recommend discounting shoes shoppers cannot buy. "
            "Separate historical evidence from "
            "current observations. Past reports guide checks but do not prove cause. "
            "Use plain retail language and never confirm a root cause or blame an "
            "employee. End exactly: These are "
            "hypotheses; the Regional Operations Lead makes the final judgment."
        ),
    )
