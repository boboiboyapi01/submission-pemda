# Web Scraping ETL Pipeline

## Overview
This project implements a Python-based **web scraping ETL pipeline** to collect product data from web sources, process the extracted information, and store it in a structured format for further analysis.

The pipeline extracts raw web data, performs cleaning and transformation, and loads the processed dataset into CSV files and Google Sheets.

---

## Features
- Automated web scraping workflow
- Data cleaning and preprocessing
- Structured dataset generation
- Export data to CSV
- Google Sheets integration
- Modular project structure for maintainability

---

## Data Pipeline Workflow

```
Extract
↓
Scrape product data from web pages

Transform
↓
Clean and process raw data

Load
↓
Export results to CSV
Upload data to Google Sheets
```

---

## Project Structure

```
tests/                 # Testing scripts
utils/                 # Helper functions
Web Scraping/          # Web scraping logic
main.py                # Main pipeline runner
products.csv           # Output dataset
requirements.txt       # Python dependencies
google-sheets-api.json # Google Sheets API credential (not included in repo)
```

---

## Technologies Used

- Python
- BeautifulSoup
- Requests
- Pandas
- Google Sheets API

---

## Installation

Clone the repository:

```
git clone https://github.com/boboiboyapi01/web-scraping-etl-pipeline.git
```

Move into the project directory:

```
cd web-scraping-etl-pipeline
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Configuration

The target website for scraping is defined in the following file:

```
Web Scraping/extract.py
```

If you want to scrape a different website, update the target URL inside this file before running the pipeline.

Example:

```python
TARGET_URL = "https://example-website.com/products"
```

Replace the URL with the website you want to scrape.

---

## Running the Pipeline

Run the main script:

```
python main.py
```

The pipeline will scrape product data, process it, and export the results to a CSV file and Google Sheets.

---

## Notes

To enable Google Sheets integration, you need to provide your own **Google Sheets API credential file**:

```
google-sheets-api.json
```

Place the credential file in the project root directory before running the pipeline.

The scraping logic is designed for a specific website structure. If the HTML structure of the target website changes, the parsing logic may need to be adjusted.

---

## Future Improvements

- Automated scheduling
- Database integration
- Logging and monitoring
- Improved error handling