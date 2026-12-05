from http.server import HTTPServer, BaseHTTPRequestHandler
import os

class Website(BaseHTTPRequestHandler):

    def do_GET(self):
        html = """
<!DOCTYPE html>
<html>
<head>
<title>A.A INNOVIX</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
body {
    margin: 0;
    background: #101827;
    color: white;
    font-family: Arial;
    text-align: center;
}

header {
    background: #087cff;
    padding: 20px;
}

h1 { font-size: 35px; }

.products {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
}

.product, #cart {
    background: #1e293b;
    padding: 20px;
    margin: 15px;
    border-radius: 12px;
    width: 240px;
}

button {
    background: #087cff;
    color: white;
    border: none;
    padding: 12px;
    border-radius: 8px;
    cursor: pointer;
    margin: 5px;
}

button:hover { background: #0055bb; }

#cart {
    width: auto;
    max-width: 600px;
    margin: 25px auto;
}

.order-button {
    background: #20b858;
    font-size: 16px;
    padding: 14px 22px;
}

.order-button:hover {
    background: #168b40;
}
</style>
</head>

<body>

<header>
<h1>A.A INNOVIX</h1>
<p>Arduino | Robotics | Electronics</p>
</header>

<h2>Our Products</h2>

<div class="products">

<div class="product">
<h3>Arduino Uno R3</h3>
<p>Price: ₹450</p>
<button onclick="addCart('Arduino Uno R3',450)">
Add to Cart
</button>
</div>

<div class="product">
<h3>Ultrasonic Sensor</h3>
<p>Price: ₹100</p>
<button onclick="addCart('Ultrasonic Sensor',100)">
Add to Cart
</button>
</div>

<div class="product">
<h3>Servo Motor</h3>
<p>Price: ₹120</p>
<button onclick="addCart('Servo Motor',120)">
Add to Cart
</button>
</div>

<div class="product">
<h3>IR Sensor</h3>
<p>Price: ₹80</p>
<button onclick="addCart('IR Sensor',80)">
Add to Cart
</button>
</div>

<div class="product">
<h3>Jumper Wires</h3>
<p>Price: ₹50</p>
<button onclick="addCart('Jumper Wires',50)">
Add to Cart
</button>
</div>

</div>

<div id="cart">
<h2>🛒 Shopping Cart</h2>
<div id="items">Your cart is empty.</div>
<h3 id="total">Total: ₹0</h3>

<button onclick="clearCart()">Clear Cart</button>

<br>

<button class="order-button" onclick="orderWhatsApp()">
Place Order on WhatsApp
</button>

</div>

<footer>
<p>© 2026 A.A INNOVIX</p>
<p>Thank you for visiting!</p>
</footer>

<script>
let cart = {};

function addCart(name, price) {
    if (cart[name]) {
        cart[name].quantity++;
    } else {
        cart[name] = {price: price, quantity: 1};
    }
    showCart();
}

function changeQuantity(name, amount) {
    cart[name].quantity += amount;

    if (cart[name].quantity <= 0) {
        delete cart[name];
    }

    showCart();
}

function removeProduct(name) {
    delete cart[name];
    showCart();
}

function clearCart() {
    cart = {};
    showCart();
}

function showCart() {
    let output = "";
    let total = 0;

    for (let name in cart) {
        let item = cart[name];
        let subtotal = item.price * item.quantity;
        total += subtotal;

        output += `
        <p><b>${name}</b></p>
        <p>₹${item.price} × ${item.quantity} = ₹${subtotal}</p>
        <button onclick="changeQuantity('${name}',1)">+</button>
        <button onclick="changeQuantity('${name}',-1)">-</button>
        <button onclick="removeProduct('${name}')">Remove</button>
        <hr>
        `;
    }

    document.getElementById("items").innerHTML =
        output || "Your cart is empty.";

    document.getElementById("total").innerHTML =
        "Total: ₹" + total;
}

function orderWhatsApp() {

    if (Object.keys(cart).length === 0) {
        alert("Please add products to your cart first!");
        return;
    }

    let message = "Hello A.A INNOVIX! I want to place an order:\n\n";
    let total = 0;

    for (let name in cart) {
        let item = cart[name];
        let subtotal = item.price * item.quantity;
        total += subtotal;

        message += name + "\n";
        message += "Quantity: " + item.quantity + "\n";
        message += "Price: ₹" + subtotal + "\n\n";
    }

    message += "Total Amount: ₹" + total;
    message += "\n\nPlease confirm availability and delivery details.";

    let phoneNumber = "917007263582";

    let url = "https://wa.me/" + phoneNumber +
              "?text=" + encodeURIComponent(message);

    window.open(url, "_blank");
}

showCart();
</script>

</body>
</html>
"""

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))


port = int(os.environ.get("PORT", 8000))

server = HTTPServer(("0.0.0.0", port), Website)

print("A.A INNOVIX Website Running!")
server.serve_forever()
