import re
import requests
from bs4 import BeautifulSoup
from database import init_db, save_product, log_price, get_lowest_recorded
from emailer import send_alert
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:124.0) "
        "Gecko/20100101 Firefox/124.0"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

import time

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
    price = float(price.get_text().replace(",", "").strip(".")) if price else None

    return {"title": title, "price": price}


if __name__ == "__main__":
    init_db()
    url = input("Paste an Amazon URL: ").strip()
    info = get_amazon_info(url)
    print(f"\nTitle : {info['title']}")
    print(f"Price : ₹{info['price']}")

    target = float(input("\nSet your target price: ₹"))

    # Save product, get back its ID
    product_id = save_product(url, info['title'], target)

    # Log this price check
    log_price(product_id, info['price'])

    # Compare with our history
    lowest = get_lowest_recorded(product_id)
    print(f"\nLowest we've recorded : ₹{lowest}")

    if info['price']<=target:
        print("price is at or below target! Alerting you via email:")
        send_alert(info['title'], info['price'], target, url)
    else:
        print(f"Not at target yet. ₹{info['price'] - target:.2f} away.")