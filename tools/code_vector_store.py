from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings


def build_vector_store(files):

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    documents = []

    for file in files:

        chunks = [
            file[i:i+1000] 
            for i in range(0, len(file), 1000)
        ]

        documents.extend(chunks)

    vector_db = FAISS.from_texts(
        documents,
        embeddings
    )

    return vector_db

def search_code(vector_db, query):

    docs = vector_db.similarity_search(
        query,
        k=3
    )

    return [
        doc.page_content
        for doc in docs
    ]