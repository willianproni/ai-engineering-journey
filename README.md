# AI Engineering Journey

My Python and AI study repository, as preparation for a postgraduate program in AI Engineering (starting March 2027).

I come from front-end development (JavaScript/TypeScript, React and React Native) and I'm moving into **AI Engineering**: building products with LLMs, RAG, agents and MCP, and shipping them to production.

## Structure

```
ai-engineering-journey/
├── exercises/       # Python exercises, one per file
└── pyproject.toml   # dependencies (managed with uv)
```

## Exercises

| # | File | Topics |
|---|---|---|
| 1 | [`ex01_word_frequency.py`](exercises/ex01_word_frequency.py) | Word frequency: `dict`, `sorted` with `lambda`, `Counter` |
| 2 | [`ex02_average_price_by_category.py`](exercises/ex02_average_price_by_category.py) | Average price per category: `defaultdict`, tuples |
| 3 | [`ex03_comprehensions.py`](exercises/ex03_comprehensions.py) | List and dict comprehensions |
| 4 | [`ex04_split_the_bill.py`](exercises/ex04_split_the_bill.py) | `input`, type conversion, f-strings, `if/elif/else`, `round` |
| 5 | [`ex05_terminal_chat_with_memory.py`](exercises/ex05_terminal_chat_with_memory.py) | Gemini API chat with memory: `while True`, lists of dicts, sliding window with negative slicing |
| 6 | [`ex06_email_triage.py`](exercises/ex06_email_triage.py) | Email triage with Gemini: functions, prompt templates, `temperature`/`max_output_tokens`, validating LLM output, `Counter` |

## Getting started

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync                                    # create the .venv and install dependencies
uv run exercises/ex01_word_frequency.py    # run an exercise
```

Some exercises call the Gemini API. Copy the example file and add your own key (`.env` is listed in `.gitignore` and never committed):

```bash
cp .env.example .env
```

## Stack

Python 3.13 · uv · Jupyter · VS Code (Pylance + Ruff) · Google Gen AI SDK
