import requests
from bs4 import BeautifulSoup
import pandas as pd

data = []

print("Amazon Scraper Started!")
print("Stop karne ke liye STOP likho.\n")

while True:

    # User se URL lena
    url = input("Amazon Product URL paste karo: ")

    # Program stop karna ho
    if url.lower() == "stop":

        print("\nProgram stopped!")

        # Excel file save
        if len(data) > 0:
            df = pd.DataFrame(data)

            df.to_excel(
                "amazon_products.xlsx",
                index=False
            )

            print("Excel file successfully save ho gayi!")

        else:
            print("Koi data nahi mila.")

        break

    try:

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        # Website request
        response = requests.get(
            url,
            headers=headers
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Product Name
        title = soup.select_one("#productTitle")

        if title:
            title = title.get_text(strip=True)
        else:
            title = "Not Found"

        # Product Price
        price = soup.select_one(".a-price .a-offscreen")

        if price:
            price = price.get_text(strip=True)
        else:
            price = "Not Found"

        # Main Image
        image = soup.select_one("#landingImage")

        if image:
            image_link = image.get("src")
        else:
            image_link = "Not Found"

        # Description
        description = soup.select_one("#feature-bullets")

        if description:
            description = description.get_text(
                " ",
                strip=True
            )
        else:
            description = "Not Found"

        # Product data
        product = {
            "Product Name": title,
            "Price": price,
            "Image Link": image_link,
            "Description": description,
            "Product URL": url
        }

        # List me add
        data.append(product)

        print("\nProduct Added Successfully!")
        print("Name:", title)
        print("Price:", price)

    except Exception as e:
        print("Error:", e)