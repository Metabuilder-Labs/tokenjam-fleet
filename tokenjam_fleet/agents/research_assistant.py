"""research_assistant — Research dept — trips DOWNSIZE.

Multi-step tool-calling agent built on the OpenAI Agents SDK with a trivial
local "search" tool over a tiny fake knowledge base. It deliberately runs on an
oversized frontier model for what is a tiny, structured task — so TokenJam's
``downsize`` analyzer flags it as a candidate for a cheaper model.

Honesty note: ``downsize`` surfaces *structural* candidates only. TokenJam never
claims a cheaper model "would have worked" — it's an estimate to review, not a
guaranteed saving.

Run:  python -m tokenjam_fleet.agents.research_assistant
"""
from dotenv import load_dotenv

from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import KB

# Oversized on purpose: a big frontier model for a trivial lookup task.
OVERSIZED_MODEL = "gpt-5.4"


def main() -> None:
    load_dotenv()
    init_telemetry("research_assistant")

    # Import after init_telemetry so instrumentation is installed first.
    from agents import Agent, Runner, function_tool

    @function_tool
    def search_kb(query: str) -> str:
        """Look up a fact about Acme Robotics in the internal knowledge base."""
        for key, value in KB.items():
            if key in query.lower():
                return value
        return "No matching entry found."

    agent = Agent(
        name="research_assistant",
        model=OVERSIZED_MODEL,
        instructions=(
            "You research questions about Acme Robotics warehouse robots. "
            "Use the search_kb tool to find facts, then answer concisely."
        ),
        tools=[search_kb],
    )

    question = (
        "How long does an Acme robot's battery last, and how fast is a swap?"
    )
    result = Runner.run_sync(agent, question)
    print(result.final_output)


if __name__ == "__main__":
    main()
