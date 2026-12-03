"""
Assignment 6 — Web Scraping Mini-Project: scraping code

This module holds everything that uses Selenium. See the Week 6 assignment page
for full instructions, and Module 6.5 for how the three modules fit together:

    scrape.py   the record dataclass and the scraping function (this file)
    clean.py    functions that convert and clean the scraped text
    main.py     runs the whole project: scrape, clean, save

Site: https://books.toscrape.com/
Write every function with type hints and a docstring (Module 1.5).
"""

from dataclasses import dataclass
from time import sleep

from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

START_URL = "https://books.toscrape.com/"


# 1. Define a dataclass for one scraped record, with one field for each piece of
#    data you collect (for example: title, price, rating, availability).
#    Store each field as text, exactly as it appears on the page.


# 2. Write the code that reads one record from its <article> element, either as
#    a class method on your dataclass (such as Book.from_article) or as a
#    separate function. Handle missing fields with try/except.


# 3. Write a function that receives the driver, loads START_URL, and collects at
#    least 50 records by following the "next" page link. Pause with sleep()
#    between pages. Return a list of your dataclass objects.
