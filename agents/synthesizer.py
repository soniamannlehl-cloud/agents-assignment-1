"""
Synthesizer Agent

TODO: Implement this agent that analyzes collected sources to identify
themes, agreements, contradictions, and gaps in the literature.

Hints:
- Define a role focused on synthesis and analysis
- Set a goal to identify themes, consensus, debates, and gaps
- Write a backstory emphasizing pattern recognition across sources
- This agent primarily reasons - may not need tools
"""

from dotenv import load_dotenv
load_dotenv()

from crewai import Agent

# TODO: Create the synthesizer agent
#
synthesizer = Agent(
    role="Research Synthesis Analyst",
    goal="Analyze the collected source evidence and identify major themes, agreements, contradictions, debates, limitations, and gaps in the AI agent literature.  Organize findings across multiple papers rather than summarizing each paper separately.",
    backstory="You are an expert literature synthesis analyst specializing in AI agents and multi-agent systems.  You are skilled at comparing evidence across academic sources, recognizing recurring patterns, separating consensus from debate, and identifying open research gaps.  You help transform raw retrieved passages into a coherent analytical structure that can be used to write a strong literature review.",
    tools=[],
    verbose=True,
    memory=True,
)