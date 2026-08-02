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
        "price": "₹499 / plate",
        "details": ["Idly with sambar", "Poori with masala", "Pongal", "Vada", "Chutney and filter coffee"]
    },
    {
        "name": "Traditional Tamil Lunch",
        "price": "₹699 / plate",
        "details": ["White rice", "Sambar", "Rasam", "Karakuzhambu", "Poriyal and appalam"]
    },
    {
        "name": "Premium Family Feast",
        "price": "₹899 / plate",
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
        "title": "Royal Wedding Setup",
        "image": "https://images.unsplash.com/photo-1519741497674-611481863552?auto=format&fit=crop&w=900&q=80"
    },
    {
        "title": "Elegant Buffet Service",
        "image": "https://images.unsplash.com/photo-1555244162-803834f70033?auto=format&fit=crop&w=900&q=80"
    },
    {
        "title": "Corporate Dining Experience",
        "image": "https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=900&q=80"
    },
    {
        "title": "Traditional Feast",
        "image": "https://images.unsplash.com/photo-1544025162-d76694265947?auto=format&fit=crop&w=900&q=80"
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
