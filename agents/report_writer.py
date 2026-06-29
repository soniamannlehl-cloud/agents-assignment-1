"""
Report Writer Agent

TODO: Implement this agent that produces a well-structured literature
review with proper citations.

Hints:
- Define a role focused on academic writing and communication
- Set a goal to produce a clear, well-organized literature review
- Write a backstory emphasizing clarity and proper attribution
- The output should be in markdown with sections:
  1. Executive Summary
  2. Introduction
  3. Methodology
  4. Findings (organized by theme)
  5. Discussion
  6. Conclusion
  7. References
"""

from dotenv import load_dotenv
load_dotenv()

from crewai import Agent

# TODO: Create the report_writer agent
#
report_writer = Agent(
    role="Academic Literature Review Writer",
    goal="Produce a clear, well-structured literature review based on the synthesized findings from the research crew. The review should include an executive summary, introduction, methodology, thematic findings, discussion, conclusion, and references",
    backstory="You are an academic writing specialist with expertise in AI agent research.  You turn research notes and synthesized findings into polished literature reviews.  You write clearly, organize ideas by theme, avoid unsupported claims, and make sure the final report includes proper citations to the source papers.",
    tools=[],
    verbose=True,
    memory=True,
)
