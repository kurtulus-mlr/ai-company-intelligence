# AI Company Intelligence

An educational Python project that analyzes one public company web page and produces an eight-section report in Turkish Markdown.

## Setup

Install the dependencies with `python -m pip install -r requirements.txt`.

- **OpenAI.** Copy `.env.example` to `.env` and set `OPENAI_API_KEY`. The project uses `gpt-6-luna`.
- **Ollama.** Leave `OPENAI_API_KEY` empty or unset. Start Ollama and run `ollama pull gemma3:4b`. The project connects to `http://localhost:11434/v1`.

Keep your real API key in your local environment or ignored `.env` file.

## Run

Run `python main.py` and enter a public company website URL. The terminal prints the Markdown text. To render it in Jupyter, run this from the project directory:

```python
from main import display_return

display_return("https://www.anthropic.com/")
```

Inspired by the website summarization exercise in Ed Donner's [LLM Engineering course](https://github.com/ed-donner/llm_engineering).
