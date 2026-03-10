from flask import Flask, render_template, request, redirect, url_for, session, flash
import os
import secrets
import warnings

app = Flask(__name__)

_secret_key = os.environ.get("SECRET_KEY")
if not _secret_key:
    _secret_key = secrets.token_hex(32)
    warnings.warn(
        "SECRET_KEY environment variable is not set. "
        "A random key has been generated for this process, which means sessions "
        "will be lost on restart. Set SECRET_KEY in production.",
        stacklevel=1,
    )
app.secret_key = _secret_key

# In-memory product catalog
PRODUCTS = [
    {
        "id": 1,
        "name": "Classic T-Shirt",
        "price": 19.99,
        "image": "https://picsum.photos/seed/tshirt/400/300",
        "description": "Soft cotton t-shirt for everyday wear.",
    },
    {
        "id": 2,
        "name": "Hoodie",
        "price": 39.99,
        "image": "https://picsum.photos/seed/hoodie/400/300",
        "description": "Warm hoodie with a clean minimalist look.",
    },
    {
        "id": 3,
        "name": "Sneakers",
        "price": 59.99,
        "image": "https://picsum.photos/seed/sneakers/400/300",
        "description": "Comfortable sneakers for walking and casual style.",
    },
    {
        "id": 4,
        "name": "Cap",
        "price": 14.99,
        "image": "https://picsum.photos/seed/cap/400/300",
        "description": "Adjustable cap for sunny days.",
    },
    {
        "id": 5,
        "name": "Backpack",
        "price": 49.99,
        "image": "https://picsum.photos/seed/backpack/400/300",
        "description": "Durable backpack with multiple compartments.",
    },
    {
        "id": 6,
        "name": "Sunglasses",
        "price": 24.99,
        "image": "https://picsum.photos/seed/sunglasses/400/300",
        "description": "UV-protective sunglasses with a sleek frame.",
    },
]


def get_product(pid: int):
    for p in PRODUCTS:
        if p["id"] == pid:
            return p
    return None


def get_cart():
    if "cart" not in session:
        session["cart"] = {}
    return session["cart"]


def cart_items():
    items = []
    total = 0.0
    for pid_str, qty in get_cart().items():
        p = get_product(int(pid_str))
        if not p:
            continue
        line_total = p["price"] * qty
        total += line_total
        items.append({"product": p, "qty": qty, "line_total": round(line_total, 2)})
    return items, round(total, 2)


def cart_count():
    return sum(get_cart().values()) if get_cart() else 0


@app.get("/")
def index():
    return render_template(
        "index.html",
        products=PRODUCTS,
        view="shop",
        cart_count=cart_count(),
    )


@app.post("/add/<int:pid>")
def add_to_cart(pid):
    p = get_product(pid)
    if p:
        cart = get_cart()
        key = str(pid)
        cart[key] = cart.get(key, 0) + 1
        session.modified = True
        flash(f'"{p["name"]}" added to cart!', "success")
    return redirect(url_for("index"))


@app.get("/cart")
def view_cart():
    items, total = cart_items()
    return render_template(
        "index.html",
        view="cart",
        cart_items=items,
        total=total,
        cart_count=cart_count(),
    )


@app.post("/update")
def update_cart():
    cart = get_cart()
    for key, val in request.form.items():
        if key.startswith("qty_"):
            pid_str = key[4:]
            try:
                qty = int(val)
            except ValueError:
                qty = 0
            if qty <= 0:
                cart.pop(pid_str, None)
            else:
                cart[pid_str] = qty
    session.modified = True
    flash("Cart updated.", "info")
    return redirect(url_for("view_cart"))


@app.post("/checkout")
def checkout():
    name = request.form.get("name", "").strip()
    address = request.form.get("address", "").strip()
    if not name or not address:
        flash("Please enter your name and address to complete checkout.", "error")
        return redirect(url_for("view_cart"))
    session["cart"] = {}
    session.modified = True
    flash(
        f"Thank you, {name}! Your order has been placed and will be shipped to: {address}",
        "success",
    )
    return redirect(url_for("index"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
