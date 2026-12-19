
from flask import Flask, jsonify, render_template
from database import get_connection
from routes.product_routes import products_bp
from routes.customer_routes import customer_bp
from routes.cart_routes import cart_bp
from routes.order_routes import order_bp

app = Flask(__name__)

# Register API routes
app.register_blueprint(products_bp)
app.register_blueprint(customer_bp)
app.register_blueprint(cart_bp)
app.register_blueprint(order_bp)


@app.route("/")
def home():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            p.product_id,
            p.product_name,
            p.description,
            p.price,
            c.category_name,
            i.stock_quantity
        FROM products p
        LEFT JOIN categories c
            ON p.category_id = c.category_id
        LEFT JOIN inventory i
            ON p.product_id = i.product_id
        ORDER BY p.product_id
    """)

    products = [dict(row) for row in cursor.fetchall()]

    cursor.close()
    connection.close()

    return render_template("home.html", products=products)

@app.route("/api")
def api_home():
    return jsonify({
        "message": "Welcome to E-Commerce API",
        "status": "Running"
    })

@app.route("/cart-dashboard")
def cart_dashboard():
    return render_template("cart.html")


@app.route("/buy-now")
def buy_now_page():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            p.product_id,
            p.product_name,
            p.description,
            p.price,
            c.category_name,
            i.stock_quantity
        FROM products p
        LEFT JOIN categories c
            ON p.category_id = c.category_id
        LEFT JOIN inventory i
            ON p.product_id = i.product_id
        ORDER BY p.product_id
    """)

    products = [dict(row) for row in cursor.fetchall()]

    cursor.close()
    connection.close()

    return render_template("buy_now.html", products=products)
if __name__ == "__main__":
    app.run(debug=True)
