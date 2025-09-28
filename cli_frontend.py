#!/usr/bin/env python3
"""Simple CLI frontend for the LinkedIn job scraper.

Usage:
  python cli_frontend.py <job_url>
or
  python cli_frontend.py    # will prompt for URL
"""
import sys
import json
from typing import Optional

from jobScraper import scrape_linkedin_job


def get_url_from_argv_or_prompt() -> Optional[str]:
    if len(sys.argv) >= 2:
        return sys.argv[1]
    try:
        return input("Enter LinkedIn job URL: ").strip()
    except EOFError:
        return None


def main() -> int:
    url = get_url_from_argv_or_prompt()
    if not url:
        print("No URL provided. Exiting.")
        return 1

    print(f"Scraping: {url}\n(This may open a browser window because the scraper uses Selenium)")
    try:
        data = scrape_linkedin_job(url)
        print(json.dumps(data, indent=2))
    except Exception as e:
        print(f"Error during scraping: {e}")
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
