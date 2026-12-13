"""Small standalone HTML text extractor for publicly accessible web pages."""
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

MAX_HTML_BYTES = 2_000_000
MAX_TEXT_CHARS = 30_000


def extract_text(html):
    """Remove common non-content elements and extract readable text."""
    soup = BeautifulSoup(html, "html.parser")
    for element in soup(["script", "style", "noscript", "svg", "nav", "footer", "header"]):
        element.decompose()
    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    content = soup.body if soup.body else soup
    text = "\n".join(content.stripped_strings)
    if not text.strip():
        raise ValueError("Web sitesinden okunabilir metin alınamadı.")
    result = f"Page title: {title}\n\n{text}" if title else text
    if len(result) > MAX_TEXT_CHARS:
        return result[:MAX_TEXT_CHARS] + "\n[Content truncated]"
    return result


def fetch_website_contents(url):
    """Download one HTML page and return its visible text."""
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("http:// veya https:// ile başlayan geçerli bir web adresi gir.")

    with requests.get(
        url,
        headers={"User-Agent": "AICompanyIntelligence/1.0 (educational project)"},
        timeout=(5, 20),
        stream=True,
    ) as response:
        response.raise_for_status()
        if "html" not in response.headers.get("Content-Type", "").lower():
            raise ValueError("Girilen adres bir HTML web sayfası döndürmedi.")
        html = bytearray()
        for chunk in response.iter_content(chunk_size=8192):
            html.extend(chunk)
            if len(html) > MAX_HTML_BYTES:
                raise ValueError("Web sayfası boyut sınırını aşıyor.")
        return f"Source URL: {response.url}\n\n{extract_text(bytes(html))}"
