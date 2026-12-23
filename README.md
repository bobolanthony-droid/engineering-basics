# engineering-basics
A small Python project practising the foundations of LLM applications
## What it shows
- Reproducible setup with uv and a lock file
- (secrets in .env)
- (Pydantic validation)
- (pytest, including the invalid-input case)
## Run it
    uv sync
    copy .env.example .env
    uv run python config.py
    uv run pytest