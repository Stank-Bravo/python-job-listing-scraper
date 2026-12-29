import csv
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"
OUTPUT_FILE = "jobs.csv"


from urllib.parse import urljoin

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


def get_text(card, tag: str, class_name: str, default: str = "N/A") -> str:
    """Safely extract stripped text from a matching child tag."""
    found = card.find(tag, class_=class_name)
    if found is None:
        return default
    return found.get_text(strip=True)


def get_detail_url(card, base_url: str, default: str = "N/A") -> str:
    """Find the 'Apply' link inside a job card and return its full URL."""
    for link in card.find_all("a", class_="card-footer-item"):
        if link.get_text(strip=True).lower() == "apply":
            href = link.get("href")
            if href:
                return urljoin(base_url, href)
    return default


def extract_jobs(cards: list, base_url: str) -> list[dict[str, str]]:
    """Extract job details from each card into a list of dictionaries."""
    jobs = []
    for card in cards:
        jobs.append(
            {
                "title": get_text(card, "h2", "title"),
                "company": get_text(card, "h3", "company"),
                "location": get_text(card, "p", "location"),
                "url": get_detail_url(card, base_url),
            }
        )
    return jobs

def save_to_csv(jobs: list[dict[str, str]], filename: str) -> None:
    """Write a list of job dictionaries to a CSV file."""
    fieldnames = ["title", "company", "location", "url"]
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(jobs)


if __name__ == "__main__":
    try:
        html = fetch_html(URL)
    except requests.RequestException as exc:
        print(f"Failed to fetch webpage: {exc}")
    else:
        cards = find_job_cards(html)
        jobs = extract_jobs(cards, URL)
        if not jobs:
            print("No job listings found.")
        else:
            save_to_csv(jobs, OUTPUT_FILE)
            print(f"Saved {len(jobs)} job listings to {OUTPUT_FILE}.")