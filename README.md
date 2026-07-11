# Public Data Extractor

A simple Python project that extracts public data from an API, converts JSON data into a pandas DataFrame, cleans text fields, creates a summary dataset, exports the results to CSV files, and prints a short analysis report.

## Features

- Connects to a public API
- Extracts JSON data
- Converts JSON into a pandas DataFrame
- Cleans text fields by removing line breaks
- Adds a word-count column for each post body
- Creates a clean summary dataset
- Exports full and summarized CSV files
- Prints a short extraction summary

## Data source

This project uses the public JSONPlaceholder API:

- Endpoint: `https://jsonplaceholder.typicode.com/posts`

The API returns sample post data including:

- `userId`
- `id`
- `title`
- `body`

## Project files

- `extractor.py` — main extraction and transformation script
- `posts_full.csv` — full exported dataset
- `posts_summary.csv` — simplified summary dataset
- `requirements.txt` — required Python libraries
- `README.md` — project documentation

## Technologies

- Python 3
- requests
- pandas

## How to run

1. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Run the script:

```bash
python extractor.py
```

## Output files

The script generates two CSV files:

### `posts_full.csv`

Contains the full extracted dataset, including:

- `userId`
- `id`
- `title`
- `body`
- `body_word_count`

### `posts_summary.csv`

Contains a cleaner summary version with:

- `userId`
- `id`
- `title`
- `body_word_count`

## Example summary output

```text
--- SUMMARY ---
Total posts extracted: 100
Total users found: 10
Average body word count: 23.85
Output files: posts_full.csv, posts_summary.csv
```

## Purpose

This project was created as a portfolio project to demonstrate basic public data extraction, API usage, JSON handling, data transformation, text cleaning, simple analysis, and CSV export with Python.

## Author

Roger Fernández