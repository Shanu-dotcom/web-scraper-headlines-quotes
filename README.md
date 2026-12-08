# Web Scraper for Headlines & Quotes

## Project overview
This Python project collects quotes, authors, and tags from the public practice website
[Quotes to Scrape](https://quotes.toscrape.com/) using `requests` and `BeautifulSoup`.
The collected information is saved in JSON and readable text formats.

## Features
- Sends HTTP requests with a descriptive User-Agent and timeout.
- Parses quote cards using BeautifulSoup CSS selectors.
- Follows the website's Next link to collect multiple pages.
- Waits one second between page requests.
- Saves data to `quotes.json` and `quotes.txt`.
- Prints the total number of quotes, most quoted author, and most common tag.
- Handles request and file errors.

## Requirements
- Python 3.8 or newer
- `requests`
- `beautifulsoup4`

## Setup
```bash
python -m venv .venv
```

Activate the environment:

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Run
```bash
python scraper.py
```

The script creates `quotes.json` and `quotes.txt` in the project folder.

## Data source and responsible scraping
The project uses `https://quotes.toscrape.com/`, a website intended for scraping practice.
It does not access login-protected pages or collect personal data. Requests use a timeout
and a one-second delay between pages. Before adapting this project to another website,
read that site's terms of use and `robots.txt`, and only collect data that is permitted.

## Files
- `scraper.py` — scraping and output-generation code
- `requirements.txt` — Python dependencies
- `quotes.json` — example output structure (replace with live results by running the script)
- `quotes.txt` — example readable output (replace with live results by running the script)
