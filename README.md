# 🕸️ Web Scraping Learning Journey

A Python-based collection of web scrapers built to automate data extraction and transform unstructured web data into organized, actionable formats.

> **Status:** This is a personal learning project where I document my evolution in web automation, from basic requests to advanced data handling.

## 🚀 Project Overview

This repository features a series of scrapers focused on performance and reliability. I started with native tools to understand the core of HTTP requests, and I am evolving towards more complex frameworks.

### Technical Highlights:

* **Foundation First:** Utilizing Python's native `urllib` to master the basics of the "Request-Response" cycle without external dependencies.
* **Anti-Bot Measures:** Implementing `User-Agent` spoofing and custom headers to simulate human-like browsing and bypass simple server restrictions (e.g., 403 Forbidden errors).
* **Scalability:** Each project is isolated in its own directory with dedicated documentation and dependencies.
* **Error Handling:** Designed to manage connection timeouts and request failures gracefully.

---

## 📂 Repository Structure

The project is organized into folders, each representing a specific scraper or study case:

```text
/ (root)
├── README.md                 # This general guide
├── .gitignore                # Global ignores (venv, cache, etc.)
│
├── 📁 01-project-name/       # Independent Project Folder
│   ├── scraper.py            # Main script
│   ├── README.md             # Specific documentation for this scraper
│   └── requirements.txt      # Dependencies for this scraper
│
└── 📁 02-project-name/       # Another Independent Project
    ├── main.py
    └── README.md
    └── requirements.txt