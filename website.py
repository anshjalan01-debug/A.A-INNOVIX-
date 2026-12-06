from http.server import HTTPServer, BaseHTTPRequestHandler
import os

# =====================================
# A.A INNOVIX - COMPLETE WEBSITE
# =====================================

WHATSAPP_NUMBER = "917007263582"

CUSTOMER_PHONE = "7007263582"
CUSTOMER_EMAIL = "order@AAinnovix.gm"

PRODUCTS = [
    {
        "id": 1,
        "name": "Arduino Uno R3",
        "price": 450,
        "description": "Arduino development board"
    },
    {
        "id": 2,
        "name": "IR Sensor",
        "price": 80,
        "description": "Infrared obstacle detection sensor"
    },
    {
        "id": 3,
        "name": "L298N Motor Driver",
        "price": 150,
        "description": "Dual motor driver module"
    },
    {
        "id": 4,
        "name": "Servo Motor",
        "price": 120,
        "description": "Servo motor for robotics"
    }
]


class Website(BaseHTTPRequestHandler):

    def do_GET(self):

        html = r"""
<!DOCTYPE html>
<html>
<head>
<title>A.A INNOVIX</title>

<meta name="viewport"
content="width=device-width, initial-scale=1">

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #101827;
    color: white;
    font-family: Arial, sans-serif;
}

header {
    background: #080e19;
    padding: 25px;
    text-align: center;
}

header h1 {
    color: #00d9ff;
    font-size: 32px;
}

nav {
    background: #172438;
    padding: 15px;
    text-align: center;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 12px;
    font-weight: bold;
}

.hero {
    text-align: center;
    padding: 50px 15px;
}

.hero h2 {
    color: #00d9ff;
    font-size: 30px;
}

.container {
    max-width: 1100px;
    margin: auto;
    padding: 20px;
}

.products {
    display: grid;
    grid-template-columns:
    repeat(auto-fit, minmax(220px, 1fr));
    gap: 20px;
}

.product {
    background: #1c2b40;
    padding: 25px;
    border-radius: 12px;
    text-align: center;
}

.product h3 {
    color: #00d9ff;
}

.price {
    font-size: 23px;
    font-weight: bold;
}

button {
    background: #00c9e8;
    border: none;
    padding: 12px 18px;
    border-radius: 7px;
    font-weight: bold;
    cursor: pointer;
    margin: 5px;
}

button:hover {
    opacity: 0.8;
}

.cart {
    background: #1c2b40;
    padding: 25px;
    border-radius: 12px;
    margin-top: 40px;
}

.cart h2 {
    color: #00d9ff;
}

.cart-item {
    border-bottom: 1px solid #526078;
    padding: 15px 0;
}

.remove {
    background: #e74c3c;
    color: white;
}

.whatsapp {
    background: #25D366;
    color: white;
    width: 100%;
    font-size: 17px;
    margin-top: 20px;
}

footer {
    background: #080e19;
    text-align: center;
    padding: 25px;
    margin-top: 50px;
}

</style>
</head>

<body>

<header>
    <h1>A.A INNOVIX</h1>
    <p>Innovation | Technology | Electronics</p>
</header>

<nav>
    <a href="#home">Home</a>
    <a href="#products">Products</a>
    <a href="#cart">My Cart</a>
</nav>

<section class="hero" id="home">
    <h2>Welcome to A.A INNOVIX</h2>
    <p>Explore the World of Electronics and Innovation.</p>
</section>

<div class="container">

    <section id="products">

        <h2>Our Products</h2>

        <div class="products" id="productList"></div>

    </section>

    <section class="cart" id="cart">

        <h2>My Shopping Cart</h2>

        <div id="cartItems">
            Your cart is empty.
        </div>

        <h3 id="total">Total: Rs. 0</h3>

        <button class="whatsapp"
        onclick="placeOrder()">
            Place Order on WhatsApp
        </button>

    </section>

</div>

<footer>
    <h3>A.A INNOVIX</h3>
    <p>Thank you for visiting our website!</p>
    <p>© 2026 A.A INNOVIX</p>
</footer>

<script>

// PRODUCTS FROM PYTHON

const products = __PRODUCTS__;

// WHATSAPP NUMBER

const whatsappNumber = "__WHATSAPP__";

// CART STORAGE

let cart = [];

try {
    cart = JSON.parse(
        localStorage.getItem("aaInnovixCart") || "[]"
    );

    if (!Array.isArray(cart)) cart = [];

} catch (error) {
    cart = [];
}

// DISPLAY PRODUCTS

function showProducts() {

    const list = document.getElementById("productList");

    list.innerHTML = products.map(p => `
        <div class="product">

            <h3>${p.name}</h3>

            <p>${p.description}</p>

            <p class="price">Rs. ${p.price}</p>

            <button onclick="addToCart(${p.id})">
                Add to Cart
            </button>

        </div>
    `).join("");

}

// SAVE CART

function saveCart() {

    localStorage.setItem(
        "aaInnovixCart",
        JSON.stringify(cart)
    );

}

// ADD TO CART

function addToCart(id) {

    const product = products.find(p => p.id === id);

    if (!product) return;

    const existing = cart.find(p => p.id === id);

    if (existing) {
        existing.quantity++;
    } else {
        cart.push({
            id: product.id,
            name: product.name,
            price: product.price,
            quantity: 1
        });
    }

    saveCart();
    showCart();

    alert("Product added to cart!");

}

// CHANGE QUANTITY

function changeQuantity(id, amount) {

    const item = cart.find(p => p.id === id);

    if (!item) return;

    item.quantity += amount;

    if (item.quantity <= 0) {
        cart = cart.filter(p => p.id !== id);
    }

    saveCart();
    showCart();

}

// REMOVE PRODUCT

function removeItem(id) {

    cart = cart.filter(p => p.id !== id);

    saveCart();
    showCart();

}

// DISPLAY CART

function showCart() {

    const cartItems =
        document.getElementById("cartItems");

    const totalElement =
        document.getElementById("total");

    if (cart.length === 0) {

        cartItems.innerHTML = "Your cart is empty.";

        totalElement.innerText = "Total: Rs. 0";

        return;

    }

    let total = 0;

    cartItems.innerHTML = cart.map(item => {

        const subtotal = item.price * item.quantity;

        total += subtotal;

        return `

        <div class="cart-item">

            <h3>${item.name}</h3>

            <p>Price: Rs. ${item.price}</p>

            <p>
                Quantity:

                <button onclick="changeQuantity(${item.id}, -1)">
                    -
                </button>

                ${item.quantity}

                <button onclick="changeQuantity(${item.id}, 1)">
                    +
                </button>
            </p>

            <p>Subtotal: Rs. ${subtotal}</p>

            <button class="remove"
            onclick="removeItem(${item.id})">
                Remove
            </button>

        </div>

        `;

    }).join("");

    totalElement.innerText =
        "Total: Rs. " + total;

}

// WHATSAPP ORDER

function placeOrder() {

    if (cart.length === 0) {

        alert("Your cart is empty!");

        return;

    }

    if (!/^91[0-9]{10}$/.test(whatsappNumber)) {

        alert("Please enter your correct WhatsApp number in Python code.");

        return;

    }

    let total = 0;

    let message = "Hello A.A INNOVIX!\n\n";
    message += "I want to place an order:\n\n";

    cart.forEach(item => {

        const subtotal = item.price * item.quantity;

        total += subtotal;

        message += item.name + "\n";
        message += "Quantity: " + item.quantity + "\n";
        message += "Subtotal: Rs. " + subtotal + "\n\n";

    });

    message += "Total Amount: Rs. " + total;

    message += "\n\nPlease confirm my order.";

    const url =
        "https://wa.me/" +
        whatsappNumber +
        "?text=" +
        encodeURIComponent(message);

    window.open(url, "_blank");

}

// START

showProducts();
showCart();

</script>

</body>
</html>
"""

        html = html.replace(
            "__PRODUCTS__",
            __import__("json").dumps(PRODUCTS)
        )

        html = html.replace(
            "__WHATSAPP__",
            WHATSAPP_NUMBER
        )

        self.send_response(200)
        self.send_header(
            "Content-type",
            "text/html; charset=utf-8"
        )
        self.send_header("Cache-Control", "no-store")
        self.end_headers()

        self.wfile.write(html.encode("utf-8"))


port = int(os.environ.get("PORT", 8000))

server = HTTPServer(("0.0.0.0", port), Website)

print("A.A INNOVIX Website Started!")

server.serve_forever()
