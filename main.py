from selenium_scraper import get_all_pages
from data_cleaning import save_to_csv

def main():
    print("Starting Web Scraping Project...")

    # Step 1: Scrape all pages
    data = get_all_pages()

    # Step 2: Save data to CSV
    save_to_csv(data)

    print("Scraping Completed Successfully!")

# Run program
if __name__ == "__main__":
    main()