from flask import Flask, render_template_string, request
import random

app = Flask(__name__)

# ------------------ McDONALD'S ------------------
mcd_mains = {
    "Big Mac": ["extra Mac Sauce", "no lettuce", "no pickles", "extra pickles", "add bacon", "extra cheese", "no onions"],
    "Quarter Pounder with Cheese": ["add bacon", "no pickles", "extra pickles", "no onions", "extra onions", "extra cheese", "add lettuce", "add tomato"],
    "Double Cheeseburger": ["no pickles", "extra pickles", "no onions", "extra onions", "extra cheese", "add bacon", "add lettuce", "add tomato"],
    "McChicken": ["add lettuce", "no lettuce", "add mayo", "no mayo", "extra mayo", "add pickles"],
    "McCrispy": ["Deluxe (lettuce & tomato)", "spicy", "add bacon", "add mayo", "no mayo", "extra pickles"],
    "Filet-O-Fish": ["extra tartar sauce", "no tartar sauce", "add cheese", "no cheese", "add lettuce"],
    "10pc Chicken McNuggets": ["BBQ sauce", "Honey Mustard", "Sweet 'N Sour", "Spicy Buffalo", "Ranch", "Honey", "Ketchup"]
}
mcd_sides = ["Small Fries", "Medium Fries", "Large Fries", "Apple Slices", "4pc Nuggets", "6pc Nuggets"]
mcd_nugget_sauces = ["BBQ", "Honey Mustard", "Sweet 'N Sour", "Spicy Buffalo", "Ranch", "Honey", "Ketchup"]
drink_sizes = ["Small", "Medium", "Large"]
sodas = ["Coca-Cola", "Diet Coke", "Sprite", "Dr Pepper", "Fanta Orange", "Hi-C Orange Lavaburst"]
other_drinks = ["Sweet Tea", "Unsweet Iced Tea", "Lemonade", "Bottled Water", "Iced Coffee (Vanilla)", "Iced Coffee (Caramel)", "Iced Coffee (Hazelnut)"]
mcd_drinks = [f"{sz} {d}" for sz in drink_sizes for d in sodas] + other_drinks
mcd_desserts = ["Apple Pie", "Vanilla Cone", "Hot Fudge Sundae", "Hot Caramel Sundae", "Oreo McFlurry", "M&M’s McFlurry", "Chocolate Shake", "Vanilla Shake", "Strawberry Shake"]

# ------------------ KFC ------------------
kfc_mains = {
    "Original Recipe Chicken": ["2 Piece", "3 Piece", "Bucket", "Family Meal"],
    "Extra Crispy Chicken": ["2 Piece", "3 Piece", "Bucket", "Family Meal"],
    "Spicy Crispy Chicken Sandwich": ["add cheese", "add pickles", "extra mayo", "no mayo"],
    "Chicken Tenders": ["3 Piece", "5 Piece"],
    "Popcorn Chicken": ["Regular", "Large"],
    "Famous Bowl": ["extra cheese", "add jalapeños", "extra gravy"]
}
kfc_sides = ["Mashed Potatoes & Gravy", "Coleslaw", "Biscuit", "Mac & Cheese", "Potato Wedges", "Corn on the Cob"]
kfc_drinks = [f"{sz} {d}" for sz in drink_sizes for d in sodas] + ["Sweet Tea", "Unsweet Iced Tea", "Lemonade", "Bottled Water"]
kfc_desserts = ["Chocolate Chip Cookie", "Chocolate Cake", "Apple Turnover"]

# ------------------ SUBWAY ------------------
subway_mains = {
    "Italian B.M.T.": ["toasted", "extra salami", "add pepperoni", "extra cheese"],
    "Turkey Breast": ["toasted", "extra lettuce", "add tomato", "add pickles", "add olives"],
    "Tuna": ["extra mayo", "add cucumber", "extra onions", "toasted"],
    "Veggie Delight": ["extra lettuce", "add spinach", "add cucumbers", "add avocado"],
    "Chicken Teriyaki": ["extra sauce", "add onions", "add peppers", "toasted"],
    "Steak & Cheese": ["extra steak", "extra cheese", "add peppers", "add onions"],
    "Meatball Marinara": ["extra sauce", "extra cheese", "add peppers", "toasted"]
}
subway_breads = ["Italian", "Wheat", "Honey Oat", "Italian Herbs & Cheese", "Flatbread", "Wrap"]
subway_sides = ["Chips", "Apples", "2 Cookies"]
subway_drinks = ["Fountain Drink", "Bottled Water", "Iced Tea", "Vitamin Water", "Gatorade"]
subway_desserts = ["Chocolate Chip Cookie", "Oatmeal Raisin Cookie", "Macadamia Nut Cookie"]

# ------------------ WENDY'S ------------------
wendys_mains = {
    "Dave's Single": ["add bacon", "no onions", "extra cheese", "extra pickles"],
    "Spicy Chicken Sandwich": ["add lettuce", "no mayo", "extra mayo", "add cheese"],
    "Asiago Ranch Chicken Club": ["grilled", "crispy", "spicy", "no ranch"],
    "Baconator": ["extra bacon", "no onion", "extra cheese"],
    "Son of Baconator": ["extra bacon", "extra cheese", "add pickles"],
    "4 for $4": ["Jr. Cheeseburger", "Crispy Chicken Sandwich", "Jr. Bacon Cheeseburger"]
}
wendys_sides = ["Small Fries", "Medium Fries", "Large Fries", "Chili", "Baked Potato", "Side Salad"]
wendys_drinks = [f"{sz} {d}" for sz in drink_sizes for d in sodas] + ["Iced Tea", "Lemonade", "Bottled Water", "Frosty-ccino"]
wendys_desserts = ["Chocolate Frosty", "Vanilla Frosty", "Strawberry Frosty"]

# ------------------ GENERATORS ------------------
def generate_mcd_order():
    main = random.choice(list(mcd_mains.keys()))
    toppings = random.sample(mcd_mains[main], k=random.randint(1, min(2, len(mcd_mains[main]))))
    main_str = f"{main} ({', '.join(toppings)})"
    side = random.choice(mcd_sides)
    if "Nuggets" in side:
        side += f" + {random.choice(mcd_nugget_sauces)} sauce"
    drink = random.choice(mcd_drinks)
    dessert = random.choice(mcd_desserts)
    return {"main": main_str, "side": side, "drink": drink, "dessert": dessert}

def generate_kfc_order():
    main = random.choice(list(kfc_mains.keys()))
    style = random.choice(kfc_mains[main])
    main_str = f"{main} ({style})"
    side = random.choice(kfc_sides)
    drink = random.choice(kfc_drinks)
    dessert = random.choice(kfc_desserts)
    return {"main": main_str, "side": side, "drink": drink, "dessert": dessert}

def generate_subway_order():
    main = random.choice(list(subway_mains.keys()))
    toppings = random.sample(subway_mains[main], k=random.randint(1, min(2, len(subway_mains[main]))))
    bread = random.choice(subway_breads)
    main_str = f"{main} on {bread} ({', '.join(toppings)})"
    side = random.choice(subway_sides)
    drink = random.choice(subway_drinks)
    dessert = random.choice(subway_desserts)
    return {"main": main_str, "side": side, "drink": drink, "dessert": dessert}

def generate_wendys_order():
    main = random.choice(list(wendys_mains.keys()))
    toppings = random.sample(wendys_mains[main], k=random.randint(1, min(2, len(wendys_mains[main]))))
    main_str = f"{main} ({', '.join(toppings)})"
    side = random.choice(wendys_sides)
    drink = random.choice(wendys_drinks)
    dessert = random.choice(wendys_desserts)
    return {"main": main_str, "side": side, "drink": drink, "dessert": dessert}

# ------------------ HTML ------------------
template = """
<!DOCTYPE html>
<html>
<head>
    <title>Fast Food Order Generator</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f8f8f8; text-align: center; padding: 40px; }
        h1 { color: #d32f2f; }
        .order-box { background: white; border-radius: 12px; padding: 20px; display: inline-block; margin-top: 20px; box-shadow: 0px 4px 8px rgba(0,0,0,0.2); }
        button { background: #d32f2f; color: white; border: none; padding: 10px 20px; font-size: 16px; cursor: pointer; border-radius: 8px; margin: 5px; }
        button:hover { background: #b71c1c; }
    </style>
</head>
<body>
    <h1>🍔 Fast Food Order Generator 🍗</h1>
    <form method="POST">
        <button type="submit" name="brand" value="mcd">McDonald's</button>
        <button type="submit" name="brand" value="kfc">KFC</button>
        <button type="submit" name="brand" value="subway">Subway</button>
        <button type="submit" name="brand" value="wendys">Wendy's</button>
    </form>
    {% if order %}
    <div class="order-box">
        <h2>{{ brand_name }} Order:</h2>
        <p><b>Main:</b> {{ order.main }}</p>
        <p><b>Side:</b> {{ order.side }}</p>
        <p><b>Drink:</b> {{ order.drink }}</p>
        <p><b>Dessert:</b> {{ order.dessert }}</p>
    </div>
    {% endif %}
</body>
</html>
"""

# ------------------ ROUTE ------------------
@app.route("/", methods=["GET", "POST"])
def home():
    order = None
    brand_name = ""
    if request.method == "POST":
        brand = request.form.get("brand")
        if brand == "mcd":
            order = generate_mcd_order()
            brand_name = "McDonald's"
        elif brand == "kfc":
            order = generate_kfc_order()
            brand_name = "KFC"
        elif brand == "subway":
            order = generate_subway_order()
            brand_name = "Subway"
        elif brand == "wendys":
            order = generate_wendys_order()
            brand_name = "Wendy's"
    return render_template_string(template, order=order, brand_name=brand_name)

if __name__ == "__main__":
    app.run(debug=True)
