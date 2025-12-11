import requests
from bs4 import BeautifulSoup
import csv

BASE_URL = "https://quotes.toscrape.com"

# --------------------------
# Step 1–5: collect all quotes from multiple pages
# --------------------------
all_quotes = []  # will store [quote, author] for ALL pages

# Let's scrape first 5 pages (1 to 5)
for page in range(1, 6):
    if page == 1:
        url = BASE_URL
    else:
        url = f"{BASE_URL}/page/{page}/"

    print(f"\nFetching page {page}: {url}")
    response = requests.get(url)

    # If page doesn't exist, stop
    if response.status_code != 200:
        print(f"Page {page} returned status {response.status_code}. Stopping.")
        break

    soup = BeautifulSoup(response.text, "html.parser")
    quote_blocks = soup.find_all("div", class_="quote")

    # If no quotes found, stop
    if not quote_blocks:
        print(f"No quotes found on page {page}. Stopping.")
        break

    print(f"  Found {len(quote_blocks)} quotes on this page.")

    for quote_block in quote_blocks:
        quote_text = quote_block.find("span", class_="text").get_text()
        quote_author = quote_block.find("small", class_="author").get_text()
        all_quotes.append([quote_text, quote_author])

print(f"\nTotal quotes collected: {len(all_quotes)}")

# --------------------------
# Step 6: Save everything to CSV
# --------------------------
csv_filename = "quotes_all_pages.csv"

with open(csv_filename, mode="w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author"])
    writer.writerows(all_quotes)

print(f"Saved all quotes to '{csv_filename}' successfully! 🎉")
