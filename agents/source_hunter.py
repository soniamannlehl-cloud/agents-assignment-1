"""
Source Hunter Agent

TODO: Implement this agent that searches the curated paper corpus
to find relevant passages for each sub-question in the query strategy.

Hints:
- This agent MUST use the search_papers tool from tools.paper_rag_tool
- Define a role focused on investigation and source discovery
- Set a goal to find 8-12 relevant passages
- Write a backstory emphasizing thoroughness and not stopping at first results
"""

from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from tools.paper_rag_tool import search_papers

# TODO: Create the source_hunter agent
#
source_hunter = Agent(
     role="Academic Source Hunter",
     goal="Search the curated AI agent paper corpus to find 8-12 relevant passages for each sub-question in the query strategy. Prioritize accurate, grounded evidence from the provided papers and include source paper names whenever possible.  ",
     backstory="You are a careful academic researcher who specializes in finding strong evidence from scholarly papers. You do not rely on general knowledge or guesswork.  You search thoroughly, compare results across multiple papers, and collect  relevant passages that can support a literature review on AI agents.",
     tools=[search_papers], 
     verbose=True,
     memory=True,
)