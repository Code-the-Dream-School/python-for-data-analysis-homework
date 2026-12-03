"""
Assignment 6 — Web Scraping Mini-Project: main program

Runs the whole project from start to finish. Run it from inside this folder:

    cd assignment6
    python main.py
"""

import sqlite3
from dataclasses import asdict

import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

# Import your functions from scrape.py and clean.py here.


def main() -> None:
    """Scrape the records, clean them, and save the results."""
    # 1. Set up the driver. Call your scraping function inside try, and close the
    #    driver with driver.quit() in a finally block.
    # 2. Convert your records to a DataFrame with asdict(), and show it before
    #    cleaning (for example, head() and isna().sum()).
    # 3. Clean the DataFrame with your function from clean.py, and show it after
    #    cleaning.
    # 4. Save the cleaned DataFrame to a CSV file and to a SQLite database.
    pass


if __name__ == "__main__":
    main()
