from flask import Flask, render_template_string
from urllib.parse import quote

app = Flask(__name__)

WHATSAPP = "2348066547827"

products = [
    {"name": "Handbags", "price": 15000, "image": "handbags.png"},
    {"name": "Handbag Collection 2", "price": 15000, "image": "handbags2.png"},
    {"name": "Handbag Collection 3", "price": 15000, "image": "handbags3.png"},
    {"name": "Sandals", "price": 10000, "image": "sandals.png"},
    {"name": "Shoes", "price": 10000, "image": "shoes.png"},
    {"name": "Slippers", "price": 7000, "image": "slippers.png"},
    {"name": "Slippers Collection 2", "price": 7000, "image": "slippers2.png"},
    {"name": "Tops", "price": 6000, "image": "tops.png"},
    {"name": "Watches", "price": 12000, "image": "watches.png"},
    {"name": "Necklaces", "price": 5000, "image": "necklaces.png"}
]

html = """
<!DOCTYPE html>
<html>
<head>
<title>Francisca Ogochukwu Store</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #fff5f8;
}

header {
    background: #8e2457;
    color: white;
    text-align: center;
    padding: 35px 10px;
}

header h1 {
    font-size: 27px;
}

header a {
    background: white;
    color: #8e2457;
    padding: 12px 20px;
    display: inline-block;
    border-radius: 8px;
    text-decoration: none;
    font-weight: bold;
}

h2 {
    text-align: center;
    color: #8e2457;
    margin-top: 30px;
}

.products {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
    padding: 15px;
}

.card {
    background: white;
    border-radius: 12px;
    padding: 12px;
    text-align: center;
    box-shadow: 0 2px 8px #ddd;
}

.card img {
    width: 100%;
    height: 160px;
    object-fit: contain;
    border-radius: 8px;
}

.card h3 {
    color: #8e2457;
}

.price {
    font-weight: bold;
    color: #333;
}

.card a {
    display: block;
    background: #25D366;
    color: white;
    padding: 10px;
    border-radius: 7px;
    text-decoration: none;
    font-weight: bold;
}

footer {
    background: #8e2457;
    color: white;
    text-align: center;
    padding: 20px;
}
</style>
</head>

<body>

<header>
<h1>FRANCISCA OGOCHUKWU STORE</h1>
<p>Fashion, Beauty and Accessories</p>
<p>Quality products at affordable prices!</p>

<a href="https://wa.me/2348066547827">
Chat with us on WhatsApp
</a>
</header>

<h2>Our Products</h2>

<div class="products">

{% for product in products %}

<div class="card">

<img src="{{ url_for('static', filename='images/' + product.image) }}"
alt="{{ product.name }}">

<h3>{{ product.name }}</h3>

<p class="price">
₦{{ "{:,}".format(product.price) }}
</p>

<a href="https://wa.me/2348066547827?text={{ ('Hello, I want to order ' + product.name)|urlencode }}">
Order on WhatsApp
</a>

</div>

{% endfor %}

</div>

<footer>
<p>FRANCISCA OGOCHUKWU STORE</p>
<p>Thank you for shopping with us!</p>
</footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html, products=products)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
