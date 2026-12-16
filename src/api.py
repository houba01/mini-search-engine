
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal

from src.search_engine import SearchEngine
from src.snippet_generator import SnippetGenerator


# Initialize the search engine
engine = SearchEngine()
document_count = engine.load_documents()

# Create FastAPI application
app = FastAPI(
    title="Mini Search Engine API",
    description="API for Keyword, Semantic, Hybrid and Phrase Search",
    version="1.0.0"
)

# Allow requests from the React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Request model
class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=500)
    search_type: Literal[
        "keyword",
        "semantic",
        "hybrid",
        "phrase"
    ] = "hybrid"
    top_k: int = Field(default=5, ge=1, le=20)


@app.get("/")
def home():
    return {
        "message": "Welcome to Mini Search Engine API",
        "status": "running",
        "documents_loaded": document_count
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "documents_loaded": document_count
    }


@app.post("/search")
def search(request: SearchRequest):
    query = request.query.strip()

    if not query:
        raise HTTPException(
            status_code=400,
            detail="Search query cannot be empty."
        )

    try:
        if request.search_type == "keyword":
            raw_results = engine.keyword_search(
                query, request.top_k
            )

        elif request.search_type == "semantic":
            raw_results = engine.semantic_search(
                query, request.top_k
            )

        elif request.search_type == "hybrid":
            raw_results = engine.hybrid_search(
                query, request.top_k
            )

        else:
            raw_results = engine.phrase_search(
                query, request.top_k
            )

        formatted_results = []

        for result in raw_results:
            if isinstance(result, dict):
                filename = result.get("filename", "")
                content = result.get("content", "")
                score = result.get("score", 0)
                match_count = result.get("match_count")

            else:
                filename, score = result[0], result[1]
                content = engine.documents.get(filename, "")
                match_count = None

            formatted_results.append({
                "filename": filename,
                "score": float(score),
                "content": content,
                "snippets": SnippetGenerator.generate_snippets(
                    content, query
                ),
                "match_count": match_count
            })

        return {
            "query": query,
            "search_type": request.search_type,
            "total_results": len(formatted_results),
            "results": formatted_results
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Search failed: {str(error)}"
        )
