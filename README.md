# Python Job Listing Scraper


A beginner-friendly Python web scraper that collects job listings from the [Fake Python Jobs](https://realpython.github.io/fake-jobs/) practice website and saves them to a CSV file.

Project URL: https://roadmap.sh/projects/job-listings-scraper


## Features

- Scrapes all 100 job postings from `https://realpython.github.io/fake-jobs/`
- Extracts four fields per listing:
  - Job title
  - Company name
  - Location
  - Job detail page URL (the **Apply** link)
- Handles basic edge cases safely (missing container, missing tags/links default to `N/A`, network/HTTP error handling)
- Exports clean UTF-8 CSV output via Python's built-in `csv` module

## Technologies Used

- Python 3
- [Requests](https://requests.readthedocs.io/) — fetch the webpage HTML
- [Beautiful Soup (`beautifulsoup4`)](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) — parse and navigate HTML
- `csv` & `urllib.parse` (Python standard library) — resolve URLs and save results

## Project Structure

```text
python-job-listing-scraper/
├── .gitignore
├── README.md
├── requirements.txt
└── scraper.py
```

Running `scraper.py` generates `jobs.csv` in the project folder.

## Setup & Usage

1. Clone this repository:
   ```powershell
   git clone https://github.com/<your-username>/python-job-listing-scraper.git
   cd python-job-listing-scraper
   ```

2. *(Optional)* Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Run the scraper:
   ```powershell
   python scraper.py
   ```

## Sample Output (`jobs.csv`)

```csv
title,company,location,url
Senior Python Developer,"Payne, Roberts and Davis","Stewartbury, AA",https://realpython.github.io/fake-jobs/jobs/senior-python-developer-0.html
```

## Ideas to Extend This Project

- Filter job listings by keyword (for example, titles containing `"Python"`)
- Extract the posting date from the `<time>` tag
- Follow each job's detail URL to scrape the full job description