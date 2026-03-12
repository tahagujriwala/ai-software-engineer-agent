from langgraph.graph import StateGraph

from agents.repo_loader import repo_loader_agent
from agents.code_analyzer import code_analyzer_agent
from agents.bug_detector import bug_detector_agent
from agents.fix_generator import fix_generator_agent
from agents.test_generator import test_generator_agent
from agents.report_generator import report_generator_agent
from agents.code_indexer import code_indexer_agent
from agents.code_retriever import code_retriever_agent
from agents.fix_verifier import fix_verifier_agent
from agents.pr_creator import pr_creator_agent

from app.state import AgentState

builder = StateGraph(AgentState)

builder.add_node("repo_loader", repo_loader_agent)
builder.add_node("code_indexer", code_indexer_agent)
builder.add_node("code_retriever", code_retriever_agent)
builder.add_node("analyze_code", code_analyzer_agent)
builder.add_node("detect_bugs", bug_detector_agent)
builder.add_node("generate_fixes", fix_generator_agent)
builder.add_node("verify_fix", fix_verifier_agent)
builder.add_node("create_pull_request", pr_creator_agent)
builder.add_node("generate_tests", test_generator_agent)
builder.add_node("generate_report", report_generator_agent)

builder.set_entry_point("repo_loader")
builder.set_finish_point("generate_report")

builder.add_edge("repo_loader", "code_indexer")
builder.add_edge("code_indexer", "code_retriever")
builder.add_edge("code_retriever", "analyze_code")
builder.add_edge("analyze_code", "detect_bugs")
builder.add_edge("detect_bugs", "generate_fixes")
builder.add_edge("generate_fixes", "verify_fix")
builder.add_edge("verify_fix", "create_pull_request")
builder.add_edge("create_pull_request", "generate_tests")
builder.add_edge("generate_tests", "generate_report")

graph = builder.compile()