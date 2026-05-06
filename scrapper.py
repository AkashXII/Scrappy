import re
import time
import requests
from bs4 import BeautifulSoup

from database import (
    init_db,
    save_product,
    log_price,
    get_lowest_recorded
)

from emailer import send_alert


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/135.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-IN,en;q=0.9",
    "Accept": (
        "text/html,application/xhtml+xml,"
        "application/xml;q=0.9,image/webp,*/*;q=0.8"
    ),
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Referer": "https://www.amazon.in/",
    "DNT": "1",
}


def clean_amazon_url(url):
    """
    Extract clean /dp/ URL from messy Amazon links.
    """

    match = re.search(r"/dp/([A-Z0-9]{10})", url)

    if match:
        asin = match.group(1)
        return f"https://www.amazon.in/dp/{asin}"

    return url


def get_amazon_info(url):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:124.0) "
            "Gecko/20100101 Firefox/124.0"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
    }

    time.sleep(2)

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.content, "html.parser")

    title = soup.find(id="productTitle")
    title = title.get_text().strip() if title else "Not found"

    price = soup.find("span", class_="a-price-whole")
    price = float(
        price.get_text().replace(",", "").strip(".")
    ) if price else None

    return {
        "title": title,
        "price": price
    }

if __name__ == "__main__": 
    init_db()
    url = input("Paste Amazon product URL: ").strip()
    info = get_amazon_info(url)
    print(f"\nTitle : {info['title']}")
    print(f"Price : ₹{info['price']}")
    if info["price"] is None:
        print("\nCould not fetch product price.")
        exit()
    target = float(input("\nSet your target price: ₹"))
    # Save product
    product_id = save_product(
        url,
        info["title"],
        target
    )
    # Log current price
    log_price(product_id, info["price"])
    # Fetch lowest recorded
    lowest = get_lowest_recorded(product_id)
    print(f"\nLowest recorded price: ₹{lowest}")
    # Alert check
    if info["price"] <= target:
        print("\nPrice is at or below target!")
        print("Sending email alert...")
        send_alert(
            info["title"],
            info["price"],
            target,
            url
        )
    else:
        difference = info["price"] - target
        print(
            f"\nNot at target yet. "
            f"₹{difference:.2f} away."
        )