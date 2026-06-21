import requests
from bs4 import BeautifulSoup
import csv


def scraper():
    """Scrape car prices and return list of [name, price]"""
    car = input("Enter car name (e.g., civic, corolla): ")
    url = f"https://www.pakwheels.com/new-cars/pricelist/{car}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    response = requests.get(url, headers=headers)
    car_data = []

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")
        tables = soup.find_all("table")

        if not tables:
            print("No tables found on the webpage.")
            return car_data

        for table in tables:
            rows = table.find_all("tr")
            for row in rows:
                cols = row.find_all("td")
                if len(cols) >= 2:
                    name = cols[0].get_text().strip()
                    price = cols[1].get_text().strip()
                    car_data.append([name, price])
                    print(f"Found: {name} - {price}")

        print(f"\n Total {len(car_data)} cars found!")

    else:
        print("Failed to retrieve the webpage.")

    return car_data


def save_to_file(data, filename):
    """Save scraped data to CSV file"""
    if not data:
        print("No data to save!")
        return

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Car Model", "Price (PKR)"])
        for car_name, price in data:
            writer.writerow([car_name, price])

    print(f"Data saved to {filename}")


# ========== MAIN PROGRAM - THIS ACTUALLY RUNS THE CODE ==========
if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("   WELCOME TO CAR PRICE SCRAPER")
    print("=" * 50 + "\n")

    # Step 1: Run the scraper (NOTE: it's scraper, NOT D\scraper)
    scraped_data = scraper()  # ← CORRECT: just scraper(), no D\scraper

    # Step 2: Save to file if we have data
    if scraped_data:
        print("\n" + "-" * 40)
        save_name = input("Enter filename to save (e.g., honda_prices): ")
        if not save_name.endswith(".csv"):
            save_name = save_name + ".csv"
        save_to_file(scraped_data, save_name)
    else:
        print("\n No data was collected. Cannot save file.")

    print("\n" + "=" * 50)
    input("Press Enter to exit...")
