import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"


def fetch_html(url: str) -> str:
    """Download and return the raw HTML of a webpage."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


def find_job_cards(html: str) -> list:
    """Parse HTML and return all job listing card elements."""
    soup = BeautifulSoup(html, "html.parser")
    container = soup.find(id="ResultsContainer")
    if container is None:
        return []
    return container.find_all("div", class_="card-content")


if __name__ == "__main__":
    try:
        html = fetch_html(URL)
    except requests.RequestException as exc:
        print(f"Failed to fetch webpage: {exc}")
    else:
        cards = find_job_cards(html)
        if not cards:
            print("No job cards found.")
        else:
            print(f"Found {len(cards)} job cards.")