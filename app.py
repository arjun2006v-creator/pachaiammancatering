import os

from flask import Flask, render_template

app = Flask(__name__)

brand_name = "Sri Pachaiamman Catering Service"

services = [
    {
        "title": "Wedding Catering",
        "description": "Elegant multi-course dining experiences, curated to create unforgettable celebrations.",
        "icon": "✦"
    },
    {
        "title": "Corporate Events",
        "description": "Premium hospitality and gourmet menus designed to impress clients, teams, and guests.",
        "icon": "✧"
    },
    {
        "title": "Traditional Feast",
        "description": "Authentic South Indian and festive spreads crafted with rich flavors and warm hospitality.",
        "icon": "❖"
    },
    {
        "title": "Private Dining",
        "description": "Intimate family and celebration dining with tailored menus, plating, and presentation.",
        "icon": "✹"
    },
]

packages = [
    {
        "name": "Morning Tiffin Special",
        "price": "₹2000 /  1000 members",
        "details": ["Idly with sambar", "Poori with masala", "Pongal", "Vada", "Chutney and filter coffee"]
    },
    {
        "name": "Traditional Tamil Lunch",
        "price": "₹3000 / 1000 members",
        "details": ["White rice", "Sambar", "Rasam", "Karakuzhambu", "Poriyal and appalam"]
    },
    {
        "name": "Premium Family Feast",
        "price": "₹2000 / 1000 members",
        "details": ["Vegetable briyani", "Chicken briyani", "Curd rice", "Veg curry", "Dessert and side dishes"]
    },
]

stats = [
    {"value": "12+", "label": "Years of Excellence"},
    {"value": "3K+", "label": "Celebrations Served"},
    {"value": "4.9/5", "label": "Guest Satisfaction"},
    {"value": "100%", "label": "Custom Menus"},
]

highlights = [
    "Custom menus tailored for weddings, corporate events, and family functions.",
    "Chef-crafted recipes using fresh ingredients and authentic flavor profiles.",
    "Luxurious presentation, buffet styling, and attentive hospitality service.",
]

gallery = [
    {
        "title": "Banana Leaf Feast",
        "image": "https://images.unsplash.com/photo-1625398407796-82650a8c135f?q=80&w=880&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D?auto=format&fit=crop&w=900&q=80"
    },
    {
        "title": "Idli with Sambar",
        "image": "https://i.pinimg.com/1200x/d5/cd/da/d5cdda22f2061de591b048b67bbf0e67.jpg?auto=format&fit=crop&w=900&q=80"
    },
    {
        "title": "Chicken Biryani",
        "image": "https://i.pinimg.com/1200x/1b/a2/8d/1ba28d6a4c5c68d01ad81981f45ea725.jpg?auto=format&fit=crop&w=900&q=80"
    },
    {
        "title": "South Indian Platter",
        "image": "https://i.pinimg.com/736x/1a/1c/41/1a1c419b8c6faab1fa450591ecbe90bf.jpg?auto=format&fit=crop&w=900&q=80"
    },
]

morning_menu = [
    "Idly",
    "Sambar",
    "Poori",
    "Pongal",
    "Vada",
    "Chutney",
    "Filter coffee"
]

night_menu = [
    "White rice",
    "Sambar",
    "Rasam",
    "Karakuzhambu",
    "Vegetable briyani",
    "Chicken briyani",
    "Curd rice",
    "Fresh side dishes"
]

@app.route('/')
def home():
    return render_template(
        'index.html',
        brand_name=brand_name,
        services=services,
        packages=packages,
        stats=stats,
        highlights=highlights,
        gallery=gallery,
        morning_menu=morning_menu,
        night_menu=night_menu,
    )


if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
