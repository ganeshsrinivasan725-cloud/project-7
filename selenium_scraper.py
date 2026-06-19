from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import logging

# Setup logging
logging.basicConfig(
    filename="output/logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def get_all_pages():
    try:
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

        base_url = "https://quotes.toscrape.com/page/{}/"
        all_data = []

        for page in range(1, 6):
            url = base_url.format(page)
            logging.info(f"Scraping page: {url}")
            print("Scraping:", url)

            driver.get(url)
            time.sleep(2)

            quotes = driver.find_elements(By.CLASS_NAME, "text")
            authors = driver.find_elements(By.CLASS_NAME, "author")

            for q, a in zip(quotes, authors):
                all_data.append({
                    "Quote": q.text,
                    "Author": a.text
                })

        driver.quit()

        logging.info("Scraping completed successfully")
        return all_data

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        print("Error occurred:", e)

        try:
            driver.quit()
        except:
            pass

        return []