"""
Модуль для парсинга веб-страниц и извлечения текста
"""

import requests
from bs4 import BeautifulSoup


def get_page_text(url: str) -> str:
    """Парсит текст со страницы"""
    try:
        response = requests.get(url, timeout=10, headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
        })
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        text = soup.get_text(" ", strip=True)

        return text

    except Exception as e:
        print(f"Ошибка при парсинге {url}: {e}")
        return ""
