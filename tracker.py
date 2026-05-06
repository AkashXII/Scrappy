from datetime import datetime
from scrapper import get_amazon_info
from database import init_db, log_price, get_lowest_recorded, get_all_products, update_last_alerted
from emailer import send_alert

def run_tracker():
    init_db()
    products = get_all_products()

    if not products:
        print("No products being tracked yet.")
        return

    today = datetime.now().strftime("%Y-%m-%d")

    for product in products:
        id, url, title, target_price, last_alerted = product

        print(f"\nChecking: {title[:50]}...")

        info = get_amazon_info(url)

        if info['price'] is None:
            print("  Could not fetch price, skipping.")
            continue

        log_price(id, info['price'])
        lowest = get_lowest_recorded(id)

        print(f"  Current : ₹{info['price']}")
        print(f"  Target  : ₹{target_price}")
        print(f"  Lowest  : ₹{lowest}")

        if info['price'] <= target_price:
            if last_alerted == today:
                print("  Target hit but already alerted today, skipping.")
            else:
                print("  Target hit! Sending alert...")
                send_alert(title, info['price'], target_price, url)
                update_last_alerted(id)
        else:
            print(f"  ₹{info['price'] - target_price:.2f} away from target.")


if __name__ == "__main__":
    run_tracker()