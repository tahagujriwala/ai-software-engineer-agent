from fastapi import FastAPI
from app.graph import graph

app = FastAPI()


@app.post("/analyze")

def analyze_repo(repo_url: str):

    result = graph.invoke({
        "repo_url": repo_url
    })

    return result["report"]


@app.post("/chat")

def chat_with_codebase(repo_url: str, question: str):

    result = graph.invoke({
        "repo_url": repo_url,
        "question": question
    })

    return result["answer"]