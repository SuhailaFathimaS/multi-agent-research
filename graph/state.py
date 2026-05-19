from typing import TypedDict, List, Dict, Optional, Any


class SearchResult(TypedDict):
    title: str
    url: str
    content: str
    score: float


class CritiqueResult(TypedDict):
    score: int
    missing_sections: List[str]
    weaknesses: List[str]
    revision_needed: bool
    improvement_instructions: str


class ResearchState(TypedDict):
    company_name: str
    user_query: str
    research_plan: List[str]
    search_queries: List[str]
    raw_search_results: List[Any]
    extracted_findings: List[str]
    summaries: List[str]
    competitor_analysis: str
    draft_report: str
    critique: Any
    revision_needed: bool
    iteration_count: int
    final_report: str
    reasoning_trace: List[str]
    errors: List[str]
