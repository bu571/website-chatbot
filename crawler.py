import requests
from bs4 import BeautifulSoup

def crawl_website(url: str):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except Exception:
        raise ValueError("Invalid or unreachable URL")

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unwanted sections
    for tag in soup(["header", "footer", "nav", "script", "style", "aside"]):
        tag.decompose()

    text = soup.get_text(separator=" ")
    text = " ".join(text.split())

    if not text:
        raise ValueError("No meaningful content found")

    return [{
        "text": text,
        "metadata": {
            "source": url,
            "title": soup.title.string if soup.title else "No Title"
        }
    }]
