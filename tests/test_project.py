import os
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from main import create_client, messages_for, summarize
from scraper import extract_text, fetch_website_contents


class ProjectTests(unittest.TestCase):
    @patch.dict(os.environ, {}, clear=True)
    @patch("main.OpenAI")
    def test_ollama_without_api_key(self, constructor):
        client, model = create_client("2")
        self.assertEqual(model, "qwen2.5:3b")
        self.assertIs(client, constructor.return_value)
        self.assertEqual(constructor.call_args.kwargs["base_url"], "http://127.0.0.1:11434/v1")
        self.assertEqual(constructor.call_args.kwargs["api_key"], "ollama")

    @patch.dict(os.environ, {}, clear=True)
    def test_openai_requires_key(self):
        with self.assertRaises(ValueError):
            create_client("1")

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-key", "OPENAI_MODEL": "test-model"}, clear=True)
    @patch("main.OpenAI")
    def test_openai_configuration(self, constructor):
        client, model = create_client("1")
        self.assertEqual(model, "test-model")
        self.assertEqual(constructor.call_args.kwargs["base_url"], "https://api.openai.com/v1")
        self.assertEqual(constructor.call_args.kwargs["api_key"], "test-key")

    def test_invalid_provider(self):
        with self.assertRaises(ValueError):
            create_client("3")

    def test_message_roles_and_content(self):
        messages = messages_for("Example company")
        self.assertEqual([m["role"] for m in messages], ["system", "user"])
        self.assertIn("Example company", messages[1]["content"])
        self.assertIn("Markdown", messages[1]["content"])

    def test_extract_text(self):
        html = "<html><head><title>Example</title></head><body><nav>Menu</nav><script>secret()</script><h1>Company</h1><p>AI services</p></body></html>"
        result = extract_text(html)
        self.assertIn("Page title: Example", result)
        self.assertIn("AI services", result)
        self.assertNotIn("secret()", result)
        self.assertNotIn("Menu", result)

    def test_invalid_url(self):
        with self.assertRaises(ValueError):
            fetch_website_contents("not-a-url")

    @patch("scraper.requests.get")
    def test_fetch_html(self, get):
        response = get.return_value.__enter__.return_value
        response.headers = {"Content-Type": "text/html; charset=utf-8"}
        response.url = "https://example.com/"
        response.iter_content.return_value = [b"<html><body>Company</body></html>"]
        self.assertIn("Company", fetch_website_contents("https://example.com"))
        response.raise_for_status.assert_called_once()

    @patch("main.fetch_website_contents", return_value="Example company")
    def test_summarize(self, fetch):
        client = Mock()
        client.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="# Rapor"))]
        )
        self.assertEqual(summarize("https://example.com", client, "test-model"), "# Rapor")
        fetch.assert_called_once_with("https://example.com")
        client.chat.completions.create.assert_called_once_with(
            model="test-model", messages=messages_for("Example company")
        )

    @patch("main.fetch_website_contents", return_value="Example company")
    def test_empty_report(self, fetch):
        client = Mock()
        client.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=None))]
        )
        with self.assertRaises(ValueError):
            summarize("https://example.com", client, "test-model")


if __name__ == "__main__":
    unittest.main()
