import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


def automate_login():
    # Configure headless Chrome options with specific window size
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    # Initialize Chrome driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # Open login page
    url = "https://quotes.toscrape.com/login"
    driver.get(url)

    wait = WebDriverWait(driver, 10)

    # Locate input fields and submit button
    username_field = wait.until(
        EC.presence_of_element_located((By.ID, "username"))
    )
    password_field = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.CSS_SELECTOR, "input[type='submit']")

    # Fill form input fields
    username_field.send_keys("admin")
    password_field.send_keys("password123")

    # Click submit button via JavaScript execution to prevent interception
    driver.execute_script("arguments[0].click();", login_button)

    # Verify successful authentication
    time.sleep(2)
    try:
        logout_button = driver.find_element(By.LINK_TEXT, "Logout")
        print("Login successful! Logout element detected.")
    except Exception:
        print("Login failed or Logout element missing.")

    driver.quit()


if __name__ == "__main__":
    automate_login()