import os
import sys
from crewai import Agent, Task, Crew
from crewai import Agent, Task, Crew

agent = Agent(
    role="Researcher",
    goal="Find the latest news about AI",
    backstory="You are skilled at searching for relevant and accurate information."
)

task = Task(
    description="Search for recent AI news and summarize it.",
    agent=agent,
    expected_output=(
        "A concise (3-5 sentence) summary of the most recent AI news items, "
        "including 1-2 source links for verification and a short note on relevance."
    )
)

crew = Crew(
    agents=[agent],
    tasks=[task]
)

if __name__ == "__main__":
    # CrewAI (via litellm/openai) requires an OpenAI API key to call the remote LLM.
    if not os.environ.get("OPENAI_API_KEY"):
        print("ERROR: OPENAI_API_KEY environment variable is not set.")
        print()
        print("Set it for this PowerShell session with:")
        print("  $env:OPENAI_API_KEY = 'sk-...'  # temporary, lasts for session")
        print()
        print("Or set it permanently (requires reopening PowerShell):")
        print("  setx OPENAI_API_KEY 'sk-...'\n")
        print("After setting the key, re-run: python Main.py")
        sys.exit(1)

    result = crew.kickoff()
    print(result)
