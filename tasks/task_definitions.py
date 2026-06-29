"""
Task Definitions for Research Crew

TODO: Define the four sequential tasks:
1. Query Expansion - Break down the research question
2. Source Hunting - Search the paper corpus
3. Synthesis - Analyze and synthesize findings
4. Report Writing - Generate the literature review

Each task should:
- Have a clear description telling the agent what to do
- Specify the agent responsible
- Define expected_output format
- Use context parameter to pass information between tasks
"""

from crewai import Task
from agents import query_expander, source_hunter, synthesizer, report_writer


def create_research_tasks(research_question: str) -> list[Task]:
    """
    Create the task pipeline for a research question.

    Args:
        research_question: The user's research question

    Returns:
        List of 4 tasks in execution order

    TODO: Implement the four tasks below
    """

    # =========================================
    # Task 1: Query Expansion
    # =========================================
    # TODO: Create a task that breaks down the research question
    # into sub-questions, keywords, and search angles
    #
    expand_task = Task(
        description=f"""
        Break down the following research question into a comprehensive search strategy:

        Research question:
        {research_question}

        Your job is to:
        1. Restate the research question clearly.
        2. Identify the main concepts in the question.
        3. Create 4-6 focused sub-questions.
        4. Generate keywords, synonyms, and related search terms.
        5. Identify search angles that will help the Source Hunter find relevant papers.
        """,
        agent=query_expander,
        expected_output="""
        A structured search strategy in markdown with:
        - Restated research question
        - Main concepts
        - 4-6 focused sub-questions
        - Keywords and synonyms
        - Search angles for finding relevant papers
        """
    )

    # =========================================
    # Task 2: Source Hunting
    # =========================================
    # TODO: Create a task that searches the paper corpus
    # Hint: Use context=[expand_task] to pass the query strategy
    #
   
    search_task = Task(
        description="""
        Use the query expansion strategy to search the curated paper corpus.

        Your job is to:
        1. Use the search_papers tool to search for evidence related to the sub-questions.
        2. Find relevant passages from multiple papers.
        3. Include source paper names or identifiers whenever available.
        4. Explain how each source connects to the research question.
        5. Prioritize evidence that can support a literature review.
        """,
        agent=source_hunter,
        context=[expand_task],
        expected_output="""
        A source evidence brief in markdown with:
        - Search strategy used
        - Relevant papers found
        - Key passages or findings from each source
        - Source names or citations
        - Notes on how each source relates to the research question
        """
    )

    # =========================================
    # Task 3: Synthesis
    # =========================================
    # TODO: Create a task that synthesizes findings into themes
    # Hint: Use context=[expand_task, search_task] for full context
    #
    synthesis_task = Task(
        description="""
        Analyze the query strategy and collected source evidence to synthesize the literature.

        Your job is to:
        1. Identify major themes across the sources.
        2. Identify areas of agreement or consensus.
        3. Identify debates, contradictions, or differences between papers.
        4. Identify limitations and gaps in the literature.
        5. Organize the findings by theme rather than by individual paper.
        """,
        agent=synthesizer,
        context=[expand_task, search_task],
        expected_output="""
        A synthesis brief in markdown with:
        - Major themes
        - Areas of consensus
        - Debates or contradictions
        - Research gaps and limitations
        - Suggested structure for the final literature review
        """
    )

    # =========================================
    # Task 4: Report Writing
    # =========================================
    # TODO: Create a task that writes the final literature review
    # Hint: Use context=[expand_task, search_task, synthesis_task]
    #
    report_task = Task(
        description=f"""
        Write a final literature review answering the research question:

        {research_question}

        Use the query strategy, retrieved source evidence, and synthesis brief as context.

        Your report should:
        1. Be clear, academic, and well organized.
        2. Use evidence from the retrieved paper corpus.
        3. Avoid unsupported claims.
        4. Include citations or source paper names where possible.
        5. Follow the required literature review structure.
        """,
        agent=report_writer,
        context=[expand_task, search_task, synthesis_task],
        expected_output="""
        A complete literature review in markdown with the following sections:
        1. Executive Summary
        2. Introduction
        3. Methodology
        4. Findings organized by theme
        5. Discussion
        6. Conclusion
        7. References
        """
    )

    # TODO: Return your tasks in order
    return [expand_task, search_task, synthesis_task, report_task]