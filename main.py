############################
# Imports
############################

import re
import json
from typing import List, TypedDict

from pydantic import BaseModel
from ddgs import DDGS

from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langgraph.graph import StateGraph, START, END

from llm import llm
from config import USER_POST_INSTRUCTIONS
from data.sample import SAMPLES
from prompts.direct_prompt import DIRECT_POST_PROMPT
from prompts.post_writer_prompt import WRITER_SYSTEM_PROMPT
from prompts.relevance_prompt import RELEVANCE_PROMPT

############################
# Chunking & Vector Store
############################

chunks = RecursiveCharacterTextSplitter(
    chunk_size=600,
    chunk_overlap=150
).split_documents(SAMPLES)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
vector_store = FAISS.from_documents(chunks, embeddings)
retriever = vector_store.as_retriever(search_kwargs={"k": 4})

############################
# State
############################

class State(TypedDict):
    topic: str
    web_context: str
    docs: List[Document]
    relevant_docs: List[Document]
    context: str
    draft: str

############################
# Web Search
############################

def web_search(state: State):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(state["topic"], max_results=3, timelimit="w"))
        snippets = [f"- {r.get('title', '')}: {r.get('body', '')}" for r in results]
        web_context = "\n".join(snippets).strip()
    except Exception:
        web_context = ""

    return {
        **state,
        "web_context": web_context
    }

############################
# Retrieve
############################

def retrieve(state: State):
    return {
        **state,
        "docs": retriever.invoke(state["topic"])
    }

############################
# Relevance Check
############################

class RelevanceDecision(BaseModel):
    is_relevant: bool


def build_relevance_prompt(topic: str, document: str) -> str:
    return f"""
{RELEVANCE_PROMPT}

Topic: {topic}

Document:
{document}
"""


def is_relevant(state: State):
    relevant_docs = []

    for doc in state["docs"]:
        prompt = build_relevance_prompt(
            state["topic"],
            doc.page_content
        )
        response = llm.invoke(prompt)

        try:
            match = re.search(r"\{.*\}", response, re.DOTALL)
            if match:
                data = json.loads(match.group())
                decision = RelevanceDecision(**data)
                if decision.is_relevant:
                    relevant_docs.append(doc)
        except Exception:
            pass

    return {
        **state,
        "relevant_docs": relevant_docs
    }

############################
# Draft Post
############################

def with_user_instructions(base_prompt: str) -> str:
    custom = USER_POST_INSTRUCTIONS.strip()
    if not custom:
        return base_prompt
    return f"{base_prompt}\n\nAdditional User Preferences (follow closely):\n{custom}"


rag_generation_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", with_user_instructions(WRITER_SYSTEM_PROMPT)),
        ("human", "Topic:\n{topic}\n\nLatest Web Context:\n{web_context}\n\nContext:\n{context}"),
    ]
)

direct_generation_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", with_user_instructions(DIRECT_POST_PROMPT)),
        ("human", "Topic:\n{topic}\n\nLatest Web Context:\n{web_context}\n\nStyle Examples:\n{context}"),
    ]
)


def draft_post(state: State):
    context = "\n\n---\n\n".join(
        [d.page_content for d in state.get("relevant_docs", [])[:2]]
    ).strip()

    messages = rag_generation_prompt.format_messages(
        topic=state["topic"],
        web_context=state.get("web_context", "") or "None",
        context=context
    )
    prompt = "\n".join([m.content for m in messages])
    out = llm.invoke(prompt)

    return {
        **state,
        "draft": out,
        "context": context
    }


def draft_general_post(state: State):
    style_context = "\n\n---\n\n".join(
        [d.page_content for d in state.get("docs", [])[:2]]
    ).strip()

    messages = direct_generation_prompt.format_messages(
        topic=state["topic"],
        web_context=state.get("web_context", "") or "None",
        context=style_context
    )
    prompt = "\n".join([m.content for m in messages])
    out = llm.invoke(prompt)

    return {
        **state,
        "draft": out,
        "context": style_context
    }


def route_after_relevance(state: State) -> str:
    if state.get("relevant_docs"):
        return "draft_post"
    return "draft_general_post"

############################
# Graph Setup & Compile
############################

g = StateGraph(State)

g.add_node("web_search", web_search)
g.add_node("retrieve", retrieve)
g.add_node("is_relevant", is_relevant)
g.add_node("draft_post", draft_post)
g.add_node("draft_general_post", draft_general_post)

g.add_edge(START, "web_search")
g.add_edge("web_search", "retrieve")
g.add_edge("retrieve", "is_relevant")
g.add_conditional_edges(
    "is_relevant",
    route_after_relevance,
    {
        "draft_post": "draft_post",
        "draft_general_post": "draft_general_post",
    },
)
g.add_edge("draft_post", END)
g.add_edge("draft_general_post", END)

app = g.compile()

############################
# Runner
############################

if __name__ == "__main__":
    result = app.invoke({"topic": "recent AI hype"})
    print("\n--- Generated Post ---\n")
    print(result["draft"])