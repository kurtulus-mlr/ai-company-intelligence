# AI Company Intelligence V1.1

A beginner-level Applied AI project that analyzes a public company web page and generates a structured Turkish report with either the OpenAI API or a local Ollama model.

## Features

- User-provided website URL and simple HTML text extraction
- Separate system and user prompts with eight research categories
- Turkish Markdown reports rendered in the terminal
- Two selectable model providers: cloud OpenAI and local Ollama (no API key)
- Environment-based API configuration and basic error handling
- Input-size limits to reduce excessive requests

The report covers company overview, products and services, technical capabilities, projects, customers, career opportunities, AI/software engineering relevance, and overall assessment.

## Setup (Windows PowerShell)

Python 3.10+ is recommended. From the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

### Option 1 — OpenAI (cloud)

Open `.env` and set your own `OPENAI_API_KEY`. Set `OPENAI_MODEL` to a Chat Completions model available to your API account. The example model name follows the original learning exercise; access to it is not guaranteed.

### Option 2 — Ollama (local, no API key)

Install [Ollama](https://ollama.com/download), make sure it is running, and download the default model:

```powershell
ollama pull qwen2.5:3b
ollama list
```

If the server is not already running, start it with `ollama serve` in a separate terminal. No `.env` file or API key is required for the default local model. Optionally set `OLLAMA_MODEL` in `.env` to another installed local chat model. The OpenAI SDK uses the local OpenAI-compatible endpoint with the non-secret placeholder `ollama`, which the local server ignores. See [Ollama's compatibility documentation](https://docs.ollama.com/api/openai-compatibility).

Never commit `.env` or a real API key. API requests may incur charges.

## Run

```powershell
.\.venv\Scripts\python.exe main.py
```

Choose `1` for OpenAI or `2` for Ollama, then enter a public company website URL, for example `https://www.anthropic.com/`. The program fetches one page and sends the extracted text to the model. The Markdown report is displayed in the terminal.

On macOS/Linux, use `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`, `cp .env.example .env`, and `.venv/bin/python main.py`.

## Offline tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Tests mock website fetching and the model client, so no API key or network access is needed.

## Project structure

- `main.py` — prompt construction, API integration, terminal interface
- `scraper.py` — independent HTML fetching and text extraction
- `requirements.txt` — Python dependencies
- `.env.example` — example configuration without secrets
- `tests/` — offline unit tests

## Limitations

This is an educational prototype, not a production research service. It analyzes only one HTML page, does not crawl subpages or execute JavaScript, and may miss information or encounter blocked websites. The report is model-generated and can contain inaccuracies. Current job openings and company claims must be independently verified. Content is limited to 30,000 extracted characters (not a token-based limit). In OpenAI mode, website text is sent to the cloud API. In Ollama mode, the default downloaded model runs locally, although fetching public web pages still requires internet access. Use public content you are permitted to process. Local models may be slower, have shorter configured context windows, truncate long inputs, and produce less accurate reports depending on hardware and model. No live provider calls were made during offline testing. The prompt attempts to resist embedded instructions but is not a guarantee against prompt injection. The URL input is intended for a trusted local user, not an internet-facing service.

## Learning attribution

Inspired by the website summarization exercise in Ed Donner's [LLM Engineering course](https://github.com/ed-donner/llm_engineering). This version adapts the exercise to company research with its own report prompt and separately implemented scraper and terminal interface. Project packaging and refinements were prepared with AI assistance.
