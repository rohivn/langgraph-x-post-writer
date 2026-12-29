# langgraph-x-post-writer

A small LangGraph RAG pipeline that generates X (Twitter) posts in a user's writing style, with optional web search for fresh context.

It uses past sample posts stored locally as style reference, checks whether any of them are actually relevant to the topic, and routes the generation accordingly—so it doesn't blindly force old tweets into new topics.

## Workflow

![Workflow](assets/graph.png)

1. **`web_search`** – Pulls a few recent snippets using DuckDuckGo (`ddgs`) for up-to-date context. If rate-limited or unavailable, it skips gracefully.
2. **`retrieve`** – Searches the local FAISS vector store for similar past posts (`all-MiniLM-L6-v2` embeddings).
3. **`is_relevant`** – Asks the LLM if the retrieved posts actually match the topic.
4. **Routing:**
   - **`draft_post`** – Writes a new post using the relevant past posts as both context and style reference.
   - **`draft_general_post`** – Writes a fresh post using the web context and retrieved posts strictly for tone/style.

## Project Structure

```text
langgraph-x-post-writer/
├── assets/
│   └── graph.png
├── data/
│   └── sample.py                # Past sample posts used for style/RAG
├── prompts/
│   ├── direct_prompt.py         # Prompt when no retrieved post is relevant
│   ├── post_writer_prompt.py    # Prompt for RAG-based drafting
│   └── relevance_prompt.py      # Prompt for the relevance check
├── config.py                    # Custom user writing preferences
├── llm.py                       # LLM setup
├── main.py                      # LangGraph pipeline and runner
└── .env.example
```

## Setup

1. Clone the repo and install dependencies:
   ```bash
   git clone https://github.com/rohivn/langgraph-x-post-writer.git
   cd langgraph-x-post-writer
   pip install langgraph langchain-core langchain-community langchain-text-splitters faiss-cpu sentence-transformers ddgs pydantic
   ```

2. Create a `.env` file from `.env.example` and add your OpenRouter API key:
   ```env
   OPENROUTER_API_KEY=your_api_key_here
   ```

3. *(Optional)* Update `data/sample.py` with your own past posts and tweak `USER_POST_INSTRUCTIONS` in `config.py`.

4. Run the pipeline:
   ```bash
   python main.py
   ```

## Notes

- Built as a lightweight backend pipeline—not meant to be a full autonomous agent.
- Right now it runs from the CLI (`main.py`) with a single hardcoded topic; hooking it up to an interface like a Telegram bot is the next logical step.
