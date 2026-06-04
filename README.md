# Amazon Product Scraper

A Python-based Amazon Product Scraper built using Selenium and Pandas.

The application allows users to search for products on Amazon, scrape multiple pages of results, and export the collected data into CSV, JSON, or Excel formats. A summary report is also generated automatically.

---

## Features

* Search any product on Amazon
* Scrape multiple result pages
* Human-like scrolling and delays
* Export data to:

  * CSV
  * JSON
  * Excel
  * All formats at once
* Automatic summary report generation
* Modular project structure
* User-controlled search term and page count

---

## Technologies Used

* Python
* Selenium
* Pandas
* Chrome WebDriver

---

## Project Structure

```text
amazon_scrape/
│
├── exporters/
│   ├── csv_exporter.py
│   ├── json_exporter.py
│   └── excel_exporter.py
│
├── scraper/
│   ├── browser.py
│   ├── amazon.py
│   └── product_parser.py
│
├── summary/
│   └── summary_generator.py
│
├── output/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Move into the project directory:

```bash
cd amazon_scrape
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python main.py
```

The program will ask:

1. Product name
2. Number of pages to scrape
3. Output format

Example:

```text
What do you want to search on Amazon?
Laptop

How many pages do you want to scrape?
5

Choose output format (csv/json/excel/all):
all
```

---

## Output Files

Generated files are stored in the `output/` directory.

Examples:

```text
output/
├── products.csv
├── products.json
├── products.xlsx
└── summary.txt
```

---

## Data Collected

The scraper collects:

* Product Title
* Price
* Rating
* Delivery Details
* Product Image URL

---

## Learning Outcomes

This project helped me understand:

* Web Scraping with Selenium
* Browser Automation
* Modular Project Structure
* Data Extraction and Processing
* Exporting Data in Multiple Formats
* File Handling in Python

---

## Disclaimer

This project was created for educational and learning purposes only. Please respect Amazon's Terms of Service and website policies when performing web scraping activities.
