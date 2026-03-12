from typing import TypedDict, List , Any

class AgentState(TypedDict):
    repo_url: str
    files: List[str]
    vector_db: Any
    relevant_code: List[str]
    question: str
    answer: str
    code_summary: str
    bugs: List[str]
    fixes: List[str]
    fix_verified: bool
    tests: List[str]
    pr_url: str
    report: str