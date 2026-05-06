from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import sqlite3

from database import init_db, save_product, get_all_products, get_lowest_recorded,log_price, DB_NAME
from scrapper import get_amazon_info
from tracker import run_tracker

app = FastAPI()
init_db()


# --- Models ---
class AddProduct(BaseModel):
    url: str
    target_price: float

class UpdateTarget(BaseModel):
    target_price: float


# --- Routes ---
@app.get("/")
def index():
    return FileResponse("static/index.html")


@app.get("/products")
def get_products():
    products = get_all_products()
    result = []
    for p in products:
        id, url, title, target_price, last_alerted = p
        lowest = get_lowest_recorded(id)
        result.append({
            "id": id,
            "url": url,
            "title": title,
            "target_price": target_price,
            "lowest_recorded": lowest,
            "last_alerted": last_alerted
        })
    return result


@app.post("/products/add")
def add_product(data: AddProduct):
    info = get_amazon_info(data.url)
    if info['price'] is None:
        raise HTTPException(status_code=400, detail="Could not fetch product from Amazon")

    product_id = save_product(data.url, info['title'], data.target_price)
    log_price(product_id, info['price'])  # ← add this line
    return {
        "message": "Product added",
        "id": product_id,
        "title": info['title'],
        "price": info['price']
    }

@app.delete("/products/{id}")
def delete_product(id: int):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM products WHERE id = ?", (id,))
    c.execute("DELETE FROM price_history WHERE product_id = ?", (id,))
    conn.commit()
    conn.close()
    return {"message": "Product deleted"}


@app.post("/products/{id}/update")
def update_target(id: int, data: UpdateTarget):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE products SET target_price = ? WHERE id = ?", (data.target_price, id))
    conn.commit()
    conn.close()
    return {"message": "Target price updated"}


@app.post("/run-check")
def run_check():
    run_tracker()
    return {"message": "Price check complete"}