import requests
from bs4 import BeautifulSoup
import pandas as pd

books = []

# Scrape Page 1 and Page 3
for page in [1, 3]:
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.find_all("article", class_="product_pod"):
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()
        rating = book.find("p", class_="star-rating")["class"][1]

        books.append({
            "Page": page,
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

# Create DataFrame
df = pd.DataFrame(books)

# Display the data
print(df)

# Save to CSV
df.to_csv("books_scraped.csv", index=False)

print("\nScraping completed successfully!")
print("CSV file saved as books_scraped.csv")
