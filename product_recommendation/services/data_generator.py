import json
import random
import os
try:
    from django.conf import settings
    BASE_DIR = settings.BASE_DIR
except:
    # Fallback to current directory structure if run as standalone script
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def generate_data(num_customers=1000, num_products=200, num_orders=100000):
    """
    Generates a large-scale dataset for testing the recommendation system.
    """
    category_map = {
        "Clothes": [
            "Cotton T-Shirt", "Slim Fit Jeans", "Silk Saree", "Designer Kurta", "Bridal Lehenga",
            "Casual Shirt", "Formal Trouser", "Hooded Sweatshirt", "Denim Jacket", "Formal Blazer",
            "Woolen Scarf", "Cotton Socks", "Leather Belt", "Silk Tie", "Summer Dress",
            "Plated Skirt", "Cashmere Sweater", "Knitted Cardigan", "Cargo Shorts", "Cotton Pajamas",
            "Athletic Tank Top", "Classic Polo Shirt", "Yellow Raincoat", "Winter Overcoat", "Leather Gloves",
            "Sun Hat", "Woolen Beanie", "One-piece Swimsuit", "Floral Bikini", "Puffer Vest",
            "Baby Bodysuit", "Denim Jumpsuit", "Floral Romper", "Yoga Leggings", "Sports Tracksuit",
            "Fleece Sweatpants", "Silk Kimono", "Rain Poncho", "Velvet Waistcoat", "Double Breasted Tuxedo"
        ],
        "Electronics": [
            "iPhone 15 Pro", "MacBook Air M2", "iPad Pro 12.9", "Samsung Galaxy S24", "Sony WH-1000XM5",
            "Bose SoundLink", "LG 65-inch OLED TV", "Canon EOS R5", "PlayStation 5", "Dell UltraSharp Monitor",
            "Logitech Mechanical Keyboard", "Razer DeathAdder Mouse", "HP LaserJet Printer", "Epson V600 Scanner", "Netgear Nighthawk Router",
            "Seagate 2TB HDD", "Anker 20000mAh Power Bank", "SanDisk 128GB Flash Drive", "Google Nest Hub", "Meta Quest 3",
            "Blue Yeti Microphone", "Logitech C920 Webcam", "BenQ 4K Projector", "Sonos Beam Soundbar", "AirPods Pro 2",
            "Kindle Paperwhite", "NVIDIA RTX 4080", "ASUS ROG Motherboard", "Intel Core i9-14900K", "Corsair 32GB RAM",
            "Samsung 990 Pro SSD", "Noctua Case Fan", "Targus Cooling Pad", "Belkin Docking Station", "APC Surge Protector",
            "TP-Link Wi-Fi Extender", "Philips Hue Bulb", "TP-Link Smart Plug", "Ecobee Thermostat", "Arlo Security Camera"
        ],
        "Grocery": [
            "Basmati Rice", "Whole Wheat Flour", "Organic Sugar", "Iodized Salt", "Sunflower Oil",
            "Assam Tea Leaves", "Instant Coffee", "Full Cream Milk", "Amul Butter", "Cheddar Cheese",
            "Greek Yogurt", "Farm Fresh Eggs", "Brown Bread", "Red Lentils", "Organic Chickpeas",
            "Rajma Kidney Beans", "Russet Potatoes", "Red Onions", "Vine Tomatoes", "Garlic Bulbs",
            "Fresh Ginger", "Red Chili Powder", "Turmeric Powder", "Coriander Powder", "Cumin Seeds",
            "Mustard Seeds", "Black Pepper", "Cinnamon Sticks", "Green Cardamom", "Cloves",
            "Raw Honey", "Strawberry Jam", "Digestive Biscuits", "Dark Chocolate", "Rolled Oats",
            "Cornflakes", "Fruit Muesli", "Penne Pasta", "Instant Noodles", "Coca-Cola 2L"
        ],
        "Skin care": [
            "Neutrogena Face Wash", "Cetaphil Moisturizer", "La Roche-Posay Sunscreen", "The Ordinary Serum", "Pixi Glow Tonic",
            "Kiehl's Face Mask", "CeraVe Cleanser", "Paula's Choice Exfoliator", "Olay Night Cream", "Estée Lauder Eye Cream",
            "Burt's Bees Lip Balm", "Nivea Body Lotion", "Dove Body Wash", "Pantene Shampoo", "L'Oréal Conditioner",
            "Bajaj Almond Hair Oil", "Bio-Oil Face Oil", "L'Occitane Hand Cream", "Scholl Foot Cream", "Maybelline BB Cream",
            "It Cosmetics CC Cream", "MAC Studio Fix Foundation", "Tarte Shape Tape Concealer", "Laura Mercier Powder", "NARS Blush",
            "Becca Highlighter", "Hoola Bronzer", "Benefit Porefessional Primer", "Urban Decay Setting Spray", "Garnier Micellar Water",
            "Cotton Pads", "Korean Sheet Mask", "Gillette Shaving Cream", "Old Spice Aftershave", "Beardo Beard Oil",
            "Aztec Secret Clay Mask", "Bioderma Micellar Water", "The Derma Co Vitamin C", "Granactive Retinoid", "Hyaluronic Acid Serum"
        ],
        "Furniture": [
            "3-Seater Leather Sofa", "Sheesham Wood Dining Table", "Ergonomic Office Chair", "King Size Storage Bed", "4-Door Wardrobe",
            "Wooden Bookshelf", "Marble Top Coffee Table", "Study Desk", "Solid Wood Side Table", "Wall Mounted TV Unit",
            "Tufted Ottoman", "Garden Bench", "Kitchen Cabinet", "Mid-Century Sideboard", "Mirrored Dresser",
            "Bedside Nightstand", "Manual Recliner", "Large Bean Bag", "Adjustable Bar Stool", "Entryway Console Table",
            "Metal Shoe Rack", "Wooden Coat Stand", "Chest of 5 Drawers", "Twin Bunk Bed", "Memory Foam Mattress",
            "Vanity Dressing Table", "Outdoor Folding Chair", "Wingback Armchair", "Loveseat Couch", "L-Shaped Sectional Sofa",
            "Velvet Daybed", "Wooden Baby Cradle", "Convertible Crib", "Makeup Vanity Set", "Kitchen Pantry Cupboard",
            "Industrial Bookshelf", "Dining Room Hutch", "Floating Media Console", "Round End Table", "Set of 3 Nested Tables"
        ]
    }
    categories = list(category_map.keys())
    
    # Products
    products = []
    pid = 1
    for category, names in category_map.items():
        for name in names:
            products.append({
                "id": f"P_{pid}",
                "name": name,
                "category": category
            })
            pid += 1

    # Customers
    customers = []
    first_names = [
        "Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Sai", "Ishaan", "Krishna", "Aryan", "Shaurya",
        "Ananya", "Diya", "Pihu", "Pari", "Angel", "Navya", "Khushi", "Myra", "Sara", "Ira",
        "Kabir", "Advik", "Arnav", "Reyansh", "Ishani", "Shanaya", "Kavya", "Avni", "Zara", "Sana",
        "Atharv", "Aavya", "Kyra", "Ruhani", "Vedika", "Zoya", "Rudra", "Ayaan", "Rishaan", "Veer",
        "Prisha", "Amaira", "Inaya", "Siya", "Vanya", "Riya", "Yash", "Abhinav", "Rohan", "Sameer"
    ]
    last_names = [
        "Sharma", "Verma", "Gupta", "Malhotra", "Kapoor", "Singh", "Kumar", "Iyer", "Reddy", "Joshi",
        "Patil", "Deshmukh", "Kulkarni", "Nair", "Pillai", "Chawla", "Aggarwal", "Bansal", "Mehra", "Khanna",
        "Gill", "Sidhu", "Dhillon", "Sethi", "Anand", "Saxena", "Dubey", "Tiwari", "Pandey", "Mishra",
        "Bhatt", "Rao", "Hegde", "Menon", "Bose", "Mukherjee", "Chatterjee", "Das", "Sen", "Roy",
        "Banerjee", "Dutta", "Ghosh", "Singhal", "Mittal", "Goel", "Jain", "Shah", "Mehta", "Parekh"
    ]
    
    for i in range(1, num_customers + 1):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        customers.append({
            "id": f"C_{i}",
            "name": name
        })

    # Orders (Mapping purchases to Order nodes)
    # We'll group the 100,000 "purchases" into roughly 30,000 orders
    orders = []
    order_items = []
    for i in range(1, 40001):
        customer_id = f"C_{random.randint(1, num_customers)}"
        orders.append({
            "id": f"O_{i}",
            "customer_id": customer_id,
            "timestamp": f"2024-04-{random.randint(1, 30)}T{random.randint(10, 22)}:00:00Z"
        })
        # Each order contains 1-5 products
        for _ in range(random.randint(1, 5)):
            order_items.append({
                "order_id": f"O_{i}",
                "product_id": f"P_{random.randint(1, pid - 1)}",
                "customer_id": customer_id # Added for redundant shortcut relationships
            })

    # Referrals
    referrals = []
    for i in range(2, num_customers + 1):
        if random.random() < 0.2:
            referrals.append({
                "referrer_id": f"C_{random.randint(1, i-1)}",
                "referred_id": f"C_{i}"
            })

    data = {
        "customers": customers,
        "products": products,
        "orders": orders,
        "order_items": order_items,
        "referrals": referrals
    }

    # Save to file
    sample_data_dir = os.path.join(BASE_DIR, 'sample_data')
    if not os.path.exists(sample_data_dir):
        os.makedirs(sample_data_dir)
        
    data_path = os.path.join(sample_data_dir, 'data.json')
    with open(data_path, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"Generated {num_customers} customers, {num_products} products, {len(orders)} orders, and {len(order_items)} items.")

if __name__ == "__main__":
    generate_data()
