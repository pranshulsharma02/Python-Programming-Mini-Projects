###  AUTOMATED DATA COLLECTOR
import requests
import pandas as pd
from bs4 import BeautifulSoup


class BookScraper:

    def __init__(self, url):
        self.url = url
        self.books = []

    def scrape_data(self):

        try:
            response = requests.get(self.url)

            if response.status_code != 200:
                print("Failed to fetch website data.")
                return

            soup = BeautifulSoup(response.text, "html.parser")

            products = soup.find_all("article", class_="product_pod")

            for product in products:

                title = product.h3.a["title"]

                price = product.find(
                    "p",
                    class_="price_color"
                ).text

                rating = product.p["class"][1]

                self.books.append({
                    "Title": title,
                    "Price": price,
                    "Rating": rating
                })

            print(f"{len(self.books)} books collected successfully!")

        except Exception as e:
            print("Error:", e)

    def save_to_csv(self, filename):

        if not self.books:
            print("No data available to save.")
            return

        df = pd.DataFrame(self.books)

        df.to_csv(filename, index=False)

        print(f"Data saved to {filename}")

    def display_books(self):

        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            print(book)


url = "https://books.toscrape.com/"

scraper = BookScraper(url)

scraper.scrape_data()

scraper.display_books()

scraper.save_to_csv("books.csv")