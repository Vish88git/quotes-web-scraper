# 📝 Quotes Web Scraper (Python)

A simple Python script that scrapes quotes and authors from  
[https://quotes.toscrape.com](https://quotes.toscrape.com) and saves them into a CSV file.

Built as a beginner project to learn:
- HTTP requests
- HTML parsing with BeautifulSoup
- Loops and lists
- Writing CSV files

---

## 🚀 What the script does

- Downloads multiple pages of quotes from `quotes.toscrape.com`
- Extracts:
  - Quote text
  - Author name
- Combines everything into one list
- Writes the data into `quotes_all_pages.csv`
- Uses UTF-8 encoding so quotes display correctly in Excel

---

## 📦 Requirements

- Python 3
- The following Python packages:

```bash
pip install requests beautifulsoup4
No other dependencies.

🧠 How to run
Open a terminal in the project folder, for example:

bash
Copy code
cd "C:\Users\Admin\Python-VSCode\Python Projects\quotes_scraper"
Run the script:

bash
Copy code
python quotes_scraper.py
The script will:

Fetch several pages (page 1, 2, 3, …)

Collect all quotes and authors

Save them into a file called:

text
Copy code
quotes_all_pages.csv
📁 Output
The CSV file has two columns:

Quote	Author
"The world as we have created it ..."	Albert Einstein
"It is our choices, Harry, that show what we truly are..."	J.K. Rowling
...	...

You can open quotes_all_pages.csv in Excel, Google Sheets, or any spreadsheet tool.

💡 Possible improvements
Automatically follow the "Next" button instead of fixed page range

Add a command-line option to choose how many pages to scrape

Save data to JSON or a SQLite database

Add basic error handling / retry logic

👨‍💻 Author
Made by Vishwas as part of a step-by-step Python learning journey and GitHub portfolio.