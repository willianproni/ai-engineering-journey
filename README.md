# AI Engineer Journey

My Python and AI study repository, as preparation for a postgraduate program in AI Engineering (starting March 2027).

I come from front-end development (JavaScript/TypeScript, React and React Native) and I'm moving into **AI Engineering**: building products with LLMs, RAG, agents and MCP, and shipping them to production.

## Structure

```
ai-engineer-journey/
├── exercises/       # Python exercises, one per file
├── notebooks/       # Jupyter notebooks (LLM APIs and experiments)
└── pyproject.toml   # dependencies (managed with uv)
```

## Exercises

| # | File | Topics |
|---|---|---|
| 1 | [`ex01_word_frequency.py`](exercises/ex01_word_frequency.py) | Word frequency: `dict`, `sorted` with `lambda`, `Counter` |
| 2 | [`ex02_average_price_by_category.py`](exercises/ex02_average_price_by_category.py) | Average price per category: `defaultdict`, tuples |
| 3 | [`ex03_comprehensions.py`](exercises/ex03_comprehensions.py) | List and dict comprehensions |
| 4 | [`ex04_split_the_bill.py`](exercises/ex04_split_the_bill.py) | `input`, type conversion, f-strings, `if/elif/else`, `round` |

## Notebooks

| # | Notebook | Topics |
|---|---|---|
| 1 | [`01_gemini_api_and_data_structures.ipynb`](notebooks/01_gemini_api_and_data_structures.ipynb) | Gemini API, chat with history, `while` loops, lists, dicts, slicing |

## Getting started

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync                                    # create the .venv and install dependencies
uv run exercises/ex01_word_frequency.py    # run an exercise
```

The notebooks call the Gemini API. Create a `.env` file in the project root (it is listed in `.gitignore` and never committed):

```
GEMINI_API_KEY=your_google_ai_studio_key
```

## Stack

Python 3.13 · uv · Jupyter · VS Code (Pylance + Ruff) · Google Gen AI SDK
