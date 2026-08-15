import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


def scrape_infinite_scroll():
    # Configure headless Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Initialize Chrome driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # Open target infinite scroll URL
    url = "https://quotes.toscrape.com/scroll"
    driver.get(url)

    last_height = driver.execute_script("return document.body.scrollHeight")

    while True:
        # Scroll down to bottom of page
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

        # Wait for new contents to load
        time.sleep(2)

        # Calculate new scrolling height and compare with last height
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

    # Extract all quotes collected after scrolling
    quotes = driver.find_elements(By.CLASS_NAME, "quote")
    print(f"Total quotes loaded via Infinite Scroll: {len(quotes)}")

    driver.quit()


if __name__ == "__main__":
    scrape_infinite_scroll()