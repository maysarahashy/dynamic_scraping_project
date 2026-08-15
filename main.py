import csv
import sqlite3
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


def setup_database(db_name="quotes.db"):
    """Creates SQLite database and quotes table if they don't exist."""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            author TEXT NOT NULL,
            text TEXT NOT NULL
        )
    """
    )
    conn.commit()
    conn.close()


def save_to_database(quotes_data, db_name="quotes.db"):
    """Inserts list of quotes into SQLite database."""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # Clear existing data to prevent duplicates on rerun
    cursor.execute("DELETE FROM quotes")

    for q in quotes_data:
        cursor.execute(
            "INSERT INTO quotes (author, text) VALUES (?, ?)",
            (q["author"], q["text"]),
        )

    conn.commit()
    conn.close()


def scrape_and_store():
    setup_database()

    # Configure headless Chrome
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    url = "https://quotes.toscrape.com/js/"
    driver.get(url)

    all_quotes = []
    page_num = 1

    while True:
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "quote")))

        quotes = driver.find_elements(By.CLASS_NAME, "quote")
        for quote in quotes:
            text = quote.find_element(By.CLASS_NAME, "text").text
            author = quote.find_element(By.CLASS_NAME, "author").text
            all_quotes.append({"author": author, "text": text})

        print(f"Page {page_num}: Scraped {len(quotes)} quotes.")

        try:
            next_button = driver.find_element(By.CSS_SELECTOR, "li.next > a")
            next_button.click()
            page_num += 1
            time.sleep(1)
        except Exception:
            print("\nFinished scraping all pages.")
            break

    driver.quit()

    # Save to CSV
    csv_file = "quotes.csv"
    with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["author", "text"])
        writer.writeheader()
        writer.writerows(all_quotes)

    # Save to SQLite DB
    save_to_database(all_quotes)
    print(f"Successfully saved {len(all_quotes)} records to 'quotes.db' and '{csv_file}'.")


if __name__ == "__main__":
    scrape_and_store()