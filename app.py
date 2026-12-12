
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("GEMINI_API_KEY")

client = (
    genai.Client(api_key=API_KEY)
    if API_KEY and API_KEY != "PASTE_YOUR_GEMINI_API_KEY_HERE"
    else None
)

products = [
    {
        "id": 1,
        "name": "Wireless Headphones",
        "category": "Electronics",
        "price": 1499,
        "old_price": 2499,
        "rating": 4.8,
        "emoji": "🎧",
        "description": "Premium wireless headphones with deep bass and comfortable ear cushions.",
        "tag": "BESTSELLER"
    },
    {
        "id": 2,
        "name": "Smart Watch Pro",
        "category": "Electronics",
        "price": 2199,
        "old_price": 3499,
        "rating": 4.7,
        "emoji": "⌚",
        "description": "Smart watch with fitness tracking, notifications and stylish design.",
        "tag": "TRENDING"
    },
    {
        "id": 3,
        "name": "Classic Sneakers",
        "category": "Fashion",
        "price": 1799,
        "old_price": 2999,
        "rating": 4.6,
        "emoji": "👟",
        "description": "Comfortable everyday sneakers with a modern and versatile look.",
        "tag": "POPULAR"
    },
    {
        "id": 4,
        "name": "Luxury Handbag",
        "category": "Fashion",
        "price": 1299,
        "old_price": 2199,
        "rating": 4.5,
        "emoji": "👜",
        "description": "Elegant handbag suitable for everyday use and special occasions.",
        "tag": "NEW"
    },
    {
        "id": 5,
        "name": "Glow Skincare Kit",
        "category": "Beauty",
        "price": 999,
        "old_price": 1599,
        "rating": 4.9,
        "emoji": "✨",
        "description": "A refreshing skincare collection for your daily beauty routine.",
        "tag": "TOP RATED"
    },
    {
        "id": 6,
        "name": "Perfume Collection",
        "category": "Beauty",
        "price": 1199,
        "old_price": 1899,
        "rating": 4.6,
        "emoji": "🌸",
        "description": "A delightful fragrance collection for everyday elegance.",
        "tag": "SPECIAL"
    },
    {
        "id": 7,
        "name": "Modern Table Lamp",
        "category": "Home",
        "price": 899,
        "old_price": 1399,
        "rating": 4.7,
        "emoji": "💡",
        "description": "Beautiful modern lamp to brighten your workspace and bedroom.",
        "tag": "DEAL"
    },
    {
        "id": 8,
        "name": "Travel Backpack",
        "category": "Accessories",
        "price": 1599,
        "old_price": 2499,
        "rating": 4.8,
        "emoji": "🎒",
        "description": "Spacious and durable backpack for travel, college and everyday use.",
        "tag": "POPULAR"
    },
    {
        "id": 9,
        "name": "Floral Summer Dress",
        "category": "Fashion",
        "price": 1299,
        "old_price": 1999,
        "rating": 4.8,
        "emoji": "👗",
        "description": "Beautiful floral summer dress with a comfortable fit, perfect for casual outings.",
        "tag": "TRENDING"
    },
    {
        "id": 10,
        "name": "Elegant Party Dress",
        "category": "Fashion",
        "price": 1899,
        "old_price": 2799,
        "rating": 4.9,
        "emoji": "💃",
        "description": "Stylish party dress suitable for celebrations and special occasions.",
        "tag": "BESTSELLER"
    },
    {
        "id": 11,
        "name": "Casual Cotton Dress",
        "category": "Fashion",
        "price": 999,
        "old_price": 1499,
        "rating": 4.7,
        "emoji": "👗",
        "description": "Soft and breathable cotton dress for everyday comfort.",
        "tag": "POPULAR"
    }
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/products")
def get_products():
    return jsonify(products)


def fallback_response(message):
    msg = message.lower()

    if any(word in msg for word in ["hello", "hi", "hey"]):
        return "Hello! 💜 Welcome to ShopMate AI. What are you looking for today?"

    if "dress" in msg:
        return (
            "👗 Here are our dresses:\n"
            "Floral Summer Dress – ₹1,299\n"
            "Elegant Party Dress – ₹1,899\n"
            "Casual Cotton Dress – ₹999.\n"
            "Which style do you prefer?"
        )

    if "headphone" in msg or "audio" in msg or "music" in msg:
        return "🎧 Wireless Headphones are available for ₹1,499. They have deep bass and comfortable ear cushions."

    if "watch" in msg:
        return "⌚ Smart Watch Pro is available for ₹2,199 with fitness tracking and smart notifications."

    if "shoe" in msg or "sneaker" in msg:
        return "👟 Classic Sneakers are available for ₹1,799. They are stylish and comfortable!"

    if "beauty" in msg or "skin" in msg or "skincare" in msg:
        return "✨ Glow Skincare Kit is available for ₹999. It is a lovely choice for your daily beauty routine!"

    if "gift" in msg:
        return "🎁 Gift ideas include Smart Watch Pro, Luxury Handbag, Perfume Collection and Wireless Headphones. Tell me your budget!"

    if "cheap" in msg or "budget" in msg or "affordable" in msg:
        return "💰 Affordable choices include Modern Table Lamp for ₹899, Glow Skincare Kit for ₹999 and Casual Cotton Dress for ₹999."

    if "offer" in msg or "discount" in msg or "sale" in msg:
        return "🎉 Check our product cards for demo discounted prices and special offers!"

    if "compare" in msg or "price" in msg:
        return "I can compare products for you! Tell me which products you want to compare."

    if "cart" in msg:
        return "🛒 Add your favourite products using the Add to Cart button. Open your cart to see the total!"

    return "I'd love to help you shop! 💜 Ask me about electronics, fashion, dresses, beauty, home products, prices or gifts."


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()

    if not message:
        return jsonify({"reply": "Please enter a message first."}), 400

    if len(message) > 1000:
        return jsonify({"reply": "Please keep your message under 1000 characters."}), 400

    catalog = "\n".join([
        f"{p['name']} | Category: {p['category']} | Price: ₹{p['price']} | Rating: {p['rating']} | {p['description']}"
        for p in products
    ])

    if client:
        try:
            prompt = f"""
You are ShopMate AI, a friendly and intelligent e-commerce shopping assistant.

Recommend products based on customer needs and budget.
Explain product features and compare available products.
Help customers find gifts.
Be polite, cheerful and concise.
Use suitable emojis.
Never invent products, prices, ratings or discounts.
Only recommend products from the catalogue below.
If a product is unavailable, say so.
Do not claim that orders or payments are completed.

AVAILABLE PRODUCT CATALOG:
{catalog}

CUSTOMER MESSAGE:
{message}
"""

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            reply = response.text or fallback_response(message)

        except Exception as e:
            print("GEMINI ERROR:", e)
            reply = fallback_response(message)

    else:
        reply = fallback_response(message)

    return jsonify({"reply": reply})


if __name__ == "__main__":
    print("ShopMate AI is starting...")
    print("Gemini API configured:", bool(client))
    app.run(debug=True)
