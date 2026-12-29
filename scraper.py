import requests

URL = "https://realpython.github.io/fake-jobs/"


def fetch_html(url: str) -> str:
    """Download and return the raw HTML of a webpage."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


if __name__ == "__main__":
    try:
        html = fetch_html(URL)
    except requests.RequestException as exc:
        print(f"Failed to fetch webpage: {exc}")
    else:
        print(f"Downloaded {len(html)} characters.")
        print(html[:200])