"""roadmap-researcher — Product dept — exercises a DOWNSIZE pattern.

A tool-calling agent (OpenAI Agents SDK) with a trivial local "search" tool over
a tiny fake knowledge base. It deliberately runs on an oversized frontier model
for what is a tiny, structured lookup — short input, short output, one tool call —
so a cost tool flags it as a candidate for a cheaper model.

Honesty note: this is a *structural* candidate only — an estimate to review,
never a claim that a cheaper model "would have worked".

Run:  python -m tokenjam_fleet.agents.roadmap_researcher
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import KB

SERVICE_NAME = "roadmap-researcher"
DEPARTMENT = "product"
PROVIDER = "openai"

# Oversized on purpose: a big frontier model for a trivial lookup task.
OVERSIZED_MODEL = "gpt-5.4"

QUESTION = "How long does Northwind AI retain raw telemetry, and where does data live?"


def build_prompts() -> list[str]:
    return [QUESTION]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    # Import after init_telemetry so instrumentation is installed first.
    from agents import Agent, Runner, function_tool

    @function_tool
    def search_kb(query: str) -> str:
        """Look up a fact about Northwind AI in the internal knowledge base."""
        for key, value in KB.items():
            if key in query.lower():
                return value
        return "No matching entry found."

    agent = Agent(
        name=SERVICE_NAME,
        model=OVERSIZED_MODEL,
        instructions=(
            "You research questions about Northwind AI's product. Use the "
            "search_kb tool to find facts, then answer concisely."
        ),
        tools=[search_kb],
    )

    # Source the prompt from build_prompts() like every other agent, so the two
    # can't drift if build_prompts() is later extended.
    result = Runner.run_sync(agent, build_prompts()[0])
    print(result.final_output)


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
