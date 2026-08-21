import json
import sys
import os
from werkzeug.security import generate_password_hash

# Ensure backend directory is in path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from app.db import db_session, init_db
from app.models import User, Product, Category, Review, Cart, Wishlist, Order, OrderItem, SearchAnalytics, ChatSession, ChatMessage
from app.services.sentiment_analyzer import analyze_sentiment

def seed_database():
    app = create_app()
    with app.app_context():
        init_db()

        # Clear existing data safely
        db_session.query(Review).delete()
        db_session.query(OrderItem).delete()
        db_session.query(Order).delete()
        db_session.query(Cart).delete()
        db_session.query(Wishlist).delete()
        db_session.query(ChatMessage).delete()
        db_session.query(ChatSession).delete()
        db_session.query(SearchAnalytics).delete()
        db_session.query(Product).delete()
        db_session.query(Category).delete()
        db_session.query(User).delete()
        db_session.commit()

        print("Cleared existing database tables.")

        # 1. Categories
        categories_names = [
            'Smartphones', 'Laptops', 'Headphones', 'Smartwatches',
            'Shoes', 'Clothing', 'Backpacks', 'Home Appliances'
        ]
        cat_objs = {}
        for cname in categories_names:
            cat = Category(name=cname)
            db_session.add(cat)
            db_session.flush()
            cat_objs[cname] = cat

        print(f"Seeded {len(cat_objs)} categories.")

        # 2. Users
        admin = User(
            name="Admin Administrator",
            email="admin@smartshop.com",
            password=generate_password_hash("admin123"),
            role="ADMIN"
        )
        customer = User(
            name="Rahul Sharma",
            email="customer@smartshop.com",
            password=generate_password_hash("customer123"),
            role="CUSTOMER"
        )
        db_session.add_all([admin, customer])
        db_session.commit()
        print("Seeded Default Admin and Customer accounts.")

        # 3. 100+ Realistic Products dataset
        products_data = [
            # Laptops (15 items)
            {
                "name": "ASUS TUF Gaming F15",
                "category": "Laptops",
                "brand": "ASUS",
                "price": 64990,
                "discount": 12,
                "rating": 4.6,
                "stock": 35,
                "description": "Powerful gaming laptop with 11th Gen Intel i5, RTX 3050 graphics, 144Hz FHD display.",
                "image_url": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=600",
                "specs": {"ram": "16GB", "storage": "512GB SSD", "processor": "Intel i5 11th Gen", "display": "15.6 inch 144Hz", "gpu": "NVIDIA RTX 3050", "purpose": "Gaming"}
            },
            {
                "name": "Apple MacBook Air M2",
                "category": "Laptops",
                "brand": "Apple",
                "price": 94900,
                "discount": 8,
                "rating": 4.8,
                "stock": 20,
                "description": "Incredibly thin laptop with M2 chip, 13.6-inch Liquid Retina display, 18-hour battery life.",
                "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600",
                "specs": {"ram": "8GB", "storage": "256GB SSD", "processor": "Apple M2", "display": "13.6 inch Retina", "battery": "18 Hours", "purpose": "Programming"}
            },
            {
                "name": "HP Pavilion 15",
                "category": "Laptops",
                "brand": "HP",
                "price": 54990,
                "discount": 10,
                "rating": 4.3,
                "stock": 40,
                "description": "Reliable everyday laptop with AMD Ryzen 5, FHD anti-glare screen, fast charging.",
                "image_url": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600",
                "specs": {"ram": "16GB", "storage": "512GB SSD", "processor": "Ryzen 5 5600H", "display": "15.6 inch FHD", "purpose": "College"}
            },
            {
                "name": "Dell Inspiron 16",
                "category": "Laptops",
                "brand": "Dell",
                "price": 68990,
                "discount": 15,
                "rating": 4.5,
                "stock": 25,
                "description": "Sleek aluminium body, Intel Core i7 12th Gen, back-lit keyboard, Waves MaxxAudio.",
                "image_url": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=600",
                "specs": {"ram": "16GB", "storage": "512GB SSD", "processor": "Intel i7 12th Gen", "display": "16 inch 2.5K", "purpose": "Programming"}
            },
            {
                "name": "Lenovo IdeaPad Gaming 3",
                "category": "Laptops",
                "brand": "Lenovo",
                "price": 52990,
                "discount": 18,
                "rating": 4.4,
                "stock": 30,
                "description": "Budget gaming powerhouse with Ryzen 5 5600H, GTX 1650, military grade durability.",
                "image_url": "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=600",
                "specs": {"ram": "8GB", "storage": "512GB SSD", "processor": "Ryzen 5 5600H", "gpu": "NVIDIA GTX 1650", "purpose": "Gaming"}
            },
            {
                "name": "ASUS ROG Strix G16",
                "category": "Laptops",
                "brand": "ASUS",
                "price": 124990,
                "discount": 10,
                "rating": 4.9,
                "stock": 15,
                "description": "Ultra gaming laptop with Intel i7 13th Gen, RTX 4060, ROG Intelligent Cooling.",
                "image_url": "https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=600",
                "specs": {"ram": "16GB", "storage": "1TB SSD", "processor": "Intel i7 13th Gen", "gpu": "RTX 4060", "purpose": "Gaming"}
            },
            {
                "name": "Acer Nitro V 15",
                "category": "Laptops",
                "brand": "Acer",
                "price": 61990,
                "discount": 14,
                "rating": 4.3,
                "stock": 45,
                "description": "High value gaming laptop with 13th Gen Intel Core i5 and RTX 3050 GPU.",
                "image_url": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=600",
                "specs": {"ram": "16GB", "storage": "512GB SSD", "processor": "Intel i5 13420H", "gpu": "RTX 3050 6GB", "purpose": "Gaming"}
            },
            {
                "name": "Lenovo Yoga Slim 7 Carbon",
                "category": "Laptops",
                "brand": "Lenovo",
                "price": 89990,
                "discount": 10,
                "rating": 4.7,
                "stock": 18,
                "description": "Ultra-lightweight carbon fiber laptop with OLED Touch Display, Intel Evo platform.",
                "image_url": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=600",
                "specs": {"ram": "16GB", "storage": "1TB SSD", "processor": "Intel i7 12th Gen", "display": "14 inch OLED Touch", "purpose": "Programming"}
            },
            {
                "name": "HP Victus 16",
                "category": "Laptops",
                "brand": "HP",
                "price": 72990,
                "discount": 15,
                "rating": 4.5,
                "stock": 28,
                "description": "16.1 inch FHD gaming laptop, Ryzen 7 7840HS, RTX 3050, OMEN Gaming Hub.",
                "image_url": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=600",
                "specs": {"ram": "16GB", "storage": "512GB SSD", "processor": "Ryzen 7 7840HS", "gpu": "RTX 3050", "purpose": "Gaming"}
            },
            {
                "name": "Apple MacBook Pro 14 M3",
                "category": "Laptops",
                "brand": "Apple",
                "price": 169900,
                "discount": 5,
                "rating": 4.9,
                "stock": 12,
                "description": "Pro power with M3 chip, Liquid Retina XDR display, HDMI & SDXC card slot.",
                "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600",
                "specs": {"ram": "18GB", "storage": "512GB SSD", "processor": "Apple M3 Pro", "display": "14.2 inch XDR", "purpose": "Programming"}
            },
            {
                "name": "Dell XPS 13",
                "category": "Laptops",
                "brand": "Dell",
                "price": 115990,
                "discount": 8,
                "rating": 4.6,
                "stock": 15,
                "description": "Iconic edge-to-edge InfinityEdge display, CNC machined aluminum, Intel i7.",
                "image_url": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=600",
                "specs": {"ram": "16GB", "storage": "512GB SSD", "processor": "Intel i7 12th Gen", "display": "13.4 inch FHD+", "purpose": "Business"}
            },
            {
                "name": "MSI GF63 Thin",
                "category": "Laptops",
                "brand": "MSI",
                "price": 49990,
                "discount": 20,
                "rating": 4.2,
                "stock": 35,
                "description": "Lightweight budget gaming laptop under 50k with GTX 1650 and 144Hz display.",
                "image_url": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=600",
                "specs": {"ram": "8GB", "storage": "512GB SSD", "processor": "Intel i5 11th Gen", "gpu": "GTX 1650", "purpose": "Gaming"}
            },
            {
                "name": "ASUS Vivobook 15",
                "category": "Laptops",
                "brand": "ASUS",
                "price": 42990,
                "discount": 15,
                "rating": 4.3,
                "stock": 50,
                "description": "Daily driver laptop with Intel Core i3 12th Gen, fingerprint sensor, ErgoSense keyboard.",
                "image_url": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600",
                "specs": {"ram": "8GB", "storage": "512GB SSD", "processor": "Intel i3 12th Gen", "purpose": "College"}
            },
            {
                "name": "Lenovo IdeaPad Slim 3",
                "category": "Laptops",
                "brand": "Lenovo",
                "price": 38990,
                "discount": 18,
                "rating": 4.2,
                "stock": 40,
                "description": "Affordable student laptop with 11th Gen Intel i3, Dolby Audio, camera shutter.",
                "image_url": "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=600",
                "specs": {"ram": "8GB", "storage": "256GB SSD", "processor": "Intel i3 11th Gen", "purpose": "College"}
            },
            {
                "name": "HP Pavilion Plus 14",
                "category": "Laptops",
                "brand": "HP",
                "price": 78990,
                "discount": 12,
                "rating": 4.6,
                "stock": 22,
                "description": "2.8K OLED 120Hz display, Intel Core i7 13th Gen, 5MP camera with noise reduction.",
                "image_url": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=600",
                "specs": {"ram": "16GB", "storage": "1TB SSD", "processor": "Intel i7 13th Gen", "display": "14 inch 2.8K OLED", "purpose": "Programming"}
            },

            # Smartphones (15 items)
            {
                "name": "Samsung Galaxy S23 FE",
                "category": "Smartphones",
                "brand": "Samsung",
                "price": 49999,
                "discount": 28,
                "rating": 4.5,
                "stock": 50,
                "description": "Flagship camera phone with 50MP OIS camera, Dynamic AMOLED 2X 120Hz, 4500mAh battery.",
                "image_url": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=600",
                "specs": {"ram": "8GB", "storage": "128GB", "camera": "50MP OIS", "battery": "4500mAh", "display": "6.4 inch AMOLED", "purpose": "Camera"}
            },
            {
                "name": "Samsung Galaxy M34 5G",
                "category": "Smartphones",
                "brand": "Samsung",
                "price": 18999,
                "discount": 24,
                "rating": 4.3,
                "stock": 60,
                "description": "Monster 6000mAh battery, 50MP No Shake Cam, 120Hz Super AMOLED display.",
                "image_url": "https://images.unsplash.com/photo-1580910051074-3eb694886505?w=600",
                "specs": {"ram": "6GB", "storage": "128GB", "camera": "50MP", "battery": "6000mAh", "display": "6.5 inch AMOLED", "purpose": "Battery"}
            },
            {
                "name": "Samsung Galaxy A54 5G",
                "category": "Smartphones",
                "brand": "Samsung",
                "price": 33499,
                "discount": 15,
                "rating": 4.4,
                "stock": 35,
                "description": "Premium glass finish, IP67 water resistance, 50MP nightography camera, 5000mAh battery.",
                "image_url": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600",
                "specs": {"ram": "8GB", "storage": "256GB", "camera": "50MP", "battery": "5000mAh", "purpose": "Camera"}
            },
            {
                "name": "Apple iPhone 15",
                "category": "Smartphones",
                "brand": "Apple",
                "price": 72990,
                "discount": 8,
                "rating": 4.8,
                "stock": 25,
                "description": "Dynamic Island, 48MP main camera with 2x Telephoto, A16 Bionic chip, USB-C port.",
                "image_url": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=600",
                "specs": {"ram": "6GB", "storage": "128GB", "camera": "48MP", "processor": "A16 Bionic", "purpose": "Camera"}
            },
            {
                "name": "Apple iPhone 13",
                "category": "Smartphones",
                "brand": "Apple",
                "price": 52990,
                "discount": 12,
                "rating": 4.7,
                "stock": 40,
                "description": "Advanced dual-camera system with Cinematic mode, A15 Bionic chip, Super Retina XDR display.",
                "image_url": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?w=600",
                "specs": {"ram": "4GB", "storage": "128GB", "camera": "12MP Dual", "processor": "A15 Bionic", "purpose": "Daily"}
            },
            {
                "name": "OnePlus 11R 5G",
                "category": "Smartphones",
                "brand": "OnePlus",
                "price": 37999,
                "discount": 15,
                "rating": 4.6,
                "stock": 30,
                "description": "Snapdragon 8+ Gen 1, 100W SUPERVOOC charging, 50MP Sony IMX890 camera, 5000mAh battery.",
                "image_url": "https://images.unsplash.com/photo-1565849904461-04a58ad377e0?w=600",
                "specs": {"ram": "16GB", "storage": "256GB", "camera": "50MP", "battery": "5000mAh", "processor": "Snapdragon 8+ Gen 1", "purpose": "Gaming"}
            },
            {
                "name": "OnePlus Nord CE 3 Lite 5G",
                "category": "Smartphones",
                "brand": "OnePlus",
                "price": 19999,
                "discount": 10,
                "rating": 4.3,
                "stock": 55,
                "description": "108MP camera system, 67W fast charging, 5000mAh battery, 120Hz display.",
                "image_url": "https://images.unsplash.com/photo-1546054454-aa26e2b734c7?w=600",
                "specs": {"ram": "8GB", "storage": "128GB", "camera": "108MP", "battery": "5000mAh", "purpose": "Camera"}
            },
            {
                "name": "Realme 12 Pro+ 5G",
                "category": "Smartphones",
                "brand": "Realme",
                "price": 29999,
                "discount": 14,
                "rating": 4.5,
                "stock": 42,
                "description": "Periscope Portrait camera with 64MP OIS, Sony IMX890 50MP main camera, luxury watch design.",
                "image_url": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=600",
                "specs": {"ram": "8GB", "storage": "256GB", "camera": "64MP Periscope", "battery": "5000mAh", "purpose": "Camera"}
            },
            {
                "name": "Xiaomi Redmi Note 13 Pro 5G",
                "category": "Smartphones",
                "brand": "Xiaomi",
                "price": 25999,
                "discount": 18,
                "rating": 4.4,
                "stock": 48,
                "description": "200MP ultra-clear OIS camera, 1.5K 120Hz AMOLED curved screen, 67W turbo charge.",
                "image_url": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600",
                "specs": {"ram": "8GB", "storage": "256GB", "camera": "200MP", "battery": "5100mAh", "purpose": "Camera"}
            },
            {
                "name": "Xiaomi Poco X6 Pro 5G",
                "category": "Smartphones",
                "brand": "Xiaomi",
                "price": 26999,
                "discount": 12,
                "rating": 4.6,
                "stock": 38,
                "description": "Flagship Dimensity 8300-Ultra processor, 120Hz AMOLED screen, WildBoost Optimization for ultimate gaming.",
                "image_url": "https://images.unsplash.com/photo-1565849904461-04a58ad377e0?w=600",
                "specs": {"ram": "12GB", "storage": "512GB", "camera": "64MP OIS", "battery": "5000mAh", "processor": "Dimensity 8300", "purpose": "Gaming"}
            },
            {
                "name": "Samsung Galaxy S24 Ultra",
                "category": "Smartphones",
                "brand": "Samsung",
                "price": 129999,
                "discount": 5,
                "rating": 4.9,
                "stock": 15,
                "description": "Galaxy AI integrated, 200MP camera, built-in S Pen, Titanium frame, Snapdragon 8 Gen 3.",
                "image_url": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=600",
                "specs": {"ram": "12GB", "storage": "512GB", "camera": "200MP", "battery": "5000mAh", "processor": "Snapdragon 8 Gen 3", "purpose": "Camera"}
            },
            {
                "name": "Motorola Edge 40 Neo",
                "category": "Smartphones",
                "brand": "Motorola",
                "price": 22999,
                "discount": 15,
                "rating": 4.4,
                "stock": 35,
                "description": "IP68 underwater protection, 144Hz curved pOLED display, 50MP OIS camera, vegan leather back.",
                "image_url": "https://images.unsplash.com/photo-1580910051074-3eb694886505?w=600",
                "specs": {"ram": "12GB", "storage": "256GB", "camera": "50MP OIS", "battery": "5000mAh", "purpose": "Daily"}
            },
            {
                "name": "iQOO Z7 Pro 5G",
                "category": "Smartphones",
                "brand": "iQOO",
                "price": 23999,
                "discount": 10,
                "rating": 4.5,
                "stock": 40,
                "description": "Slimmest 3D curved AMOLED display in segment, Dimensity 7200, 64MP Aura Light OIS camera.",
                "image_url": "https://images.unsplash.com/photo-1546054454-aa26e2b734c7?w=600",
                "specs": {"ram": "8GB", "storage": "256GB", "camera": "64MP", "battery": "4600mAh", "purpose": "Gaming"}
            },
            {
                "name": "Realme Narzo 60x 5G",
                "category": "Smartphones",
                "brand": "Realme",
                "price": 12999,
                "discount": 18,
                "rating": 4.2,
                "stock": 60,
                "description": "Budget 5G phone under 15k, 50MP AI camera, 33W SUPERVOOC charge, 5000mAh battery.",
                "image_url": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=600",
                "specs": {"ram": "6GB", "storage": "128GB", "camera": "50MP", "battery": "5000mAh", "purpose": "Battery"}
            },
            {
                "name": "Apple iPhone 14 Plus",
                "category": "Smartphones",
                "brand": "Apple",
                "price": 66990,
                "discount": 16,
                "rating": 4.7,
                "stock": 20,
                "description": "Big 6.7-inch Super Retina XDR display, longest battery life on an iPhone 14, Crash Detection.",
                "image_url": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=600",
                "specs": {"ram": "6GB", "storage": "128GB", "camera": "12MP Dual", "battery": "4325mAh", "purpose": "Battery"}
            },

            # Headphones (12 items)
            {
                "name": "Sony WH-1000XM5 Wireless Headphones",
                "category": "Headphones",
                "brand": "Sony",
                "price": 29990,
                "discount": 14,
                "rating": 4.8,
                "stock": 30,
                "description": "Industry leading Noise Cancellation with 8 microphones, 30-hour battery life, speak-to-chat.",
                "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600",
                "specs": {"type": "Over-Ear", "anc": "Yes", "battery": "30 Hours", "bluetooth": "v5.2", "purpose": "Music"}
            },
            {
                "name": "Sony WH-CH720N ANC Headphones",
                "category": "Headphones",
                "brand": "Sony",
                "price": 9990,
                "discount": 33,
                "rating": 4.5,
                "stock": 45,
                "description": "Lightweight noise cancelling wireless headphones with V1 processor and 35H battery life.",
                "image_url": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=600",
                "specs": {"type": "Over-Ear", "anc": "Yes", "battery": "35 Hours", "purpose": "Daily"}
            },
            {
                "name": "Bose QuietComfort 45",
                "category": "Headphones",
                "brand": "Bose",
                "price": 24900,
                "discount": 10,
                "rating": 4.7,
                "stock": 20,
                "description": "Iconic quiet comfort, tri-port acoustic architecture, Quiet and Aware modes.",
                "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600",
                "specs": {"type": "Over-Ear", "anc": "Yes", "battery": "24 Hours", "purpose": "Music"}
            },
            {
                "name": "boAt Rockerz 550 Wireless",
                "category": "Headphones",
                "brand": "boAt",
                "price": 1999,
                "discount": 60,
                "rating": 4.2,
                "stock": 80,
                "description": "Over-ear bluetooth headphone with 50mm drivers, physical noise isolation, 20H playback.",
                "image_url": "https://images.unsplash.com/photo-1484704849700-f032a568e944?w=600",
                "specs": {"type": "Over-Ear", "anc": "No", "battery": "20 Hours", "purpose": "Budget"}
            },
            {
                "name": "boAt Airdopes 141 TWS",
                "category": "Headphones",
                "brand": "boAt",
                "price": 1299,
                "discount": 70,
                "rating": 4.1,
                "stock": 100,
                "description": "True wireless earbuds with 42H total playtime, ENx noise cancellation for calls, IPX4.",
                "image_url": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=600",
                "specs": {"type": "In-Ear TWS", "anc": "ENx Calls", "battery": "42 Hours", "purpose": "College"}
            },
            {
                "name": "JBL Tune 760NC",
                "category": "Headphones",
                "brand": "JBL",
                "price": 5499,
                "discount": 30,
                "rating": 4.4,
                "stock": 40,
                "description": "JBL Pure Bass Sound, Active Noise Cancelling, 35H battery with ANC on.",
                "image_url": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=600",
                "specs": {"type": "Over-Ear", "anc": "Yes", "battery": "35 Hours", "purpose": "Music"}
            },
            {
                "name": "Apple AirPods Pro (2nd Gen)",
                "category": "Headphones",
                "brand": "Apple",
                "price": 22900,
                "discount": 8,
                "rating": 4.9,
                "stock": 25,
                "description": "H2 chip, 2x more Active Noise Cancellation, Adaptive Audio, USB-C MagSafe Case.",
                "image_url": "https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?w=600",
                "specs": {"type": "In-Ear TWS", "anc": "Yes", "battery": "30 Hours Case", "purpose": "Music"}
            },
            {
                "name": "OnePlus Buds 3 TWS",
                "category": "Headphones",
                "brand": "OnePlus",
                "price": 5499,
                "discount": 15,
                "rating": 4.5,
                "stock": 50,
                "description": "49dB Smart Adaptive ANC, Dual drivers, LHDC 5.0 Hi-Res audio, 44 hours playback.",
                "image_url": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=600",
                "specs": {"type": "In-Ear TWS", "anc": "49dB ANC", "battery": "44 Hours", "purpose": "Daily"}
            },
            {
                "name": "Realme Buds Air 5 Pro",
                "category": "Headphones",
                "brand": "Realme",
                "price": 4999,
                "discount": 20,
                "rating": 4.5,
                "stock": 45,
                "description": "50dB Active Noise Cancellation, RealBoost Dual Drivers, 360 Spatial Audio effect.",
                "image_url": "https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?w=600",
                "specs": {"type": "In-Ear TWS", "anc": "50dB ANC", "battery": "40 Hours", "purpose": "Gaming"}
            },
            {
                "name": "Sony WF-1000XM5 TWS Earbuds",
                "category": "Headphones",
                "brand": "Sony",
                "price": 21990,
                "discount": 12,
                "rating": 4.7,
                "stock": 20,
                "description": "Astonishing sound quality with multi-driver system, top Noise Cancellation TWS in world.",
                "image_url": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=600",
                "specs": {"type": "In-Ear TWS", "anc": "Yes", "battery": "24 Hours", "purpose": "Music"}
            },
            {
                "name": "JBL Wave Flex TWS",
                "category": "Headphones",
                "brand": "JBL",
                "price": 2799,
                "discount": 44,
                "rating": 4.2,
                "stock": 60,
                "description": "Open-ear ergonomic earbuds, 32H battery life, hands-free calls with VoiceAware.",
                "image_url": "https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?w=600",
                "specs": {"type": "In-Ear TWS", "anc": "No", "battery": "32 Hours", "purpose": "College"}
            },
            {
                "name": "Sennheiser HD 450BT",
                "category": "Headphones",
                "brand": "Sony",
                "price": 11990,
                "discount": 20,
                "rating": 4.6,
                "stock": 18,
                "description": "Active noise cancellation, wireless Bluetooth 5.0, AAC and aptX Low Latency support.",
                "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600",
                "specs": {"type": "Over-Ear", "anc": "Yes", "battery": "30 Hours", "purpose": "Music"}
            },

            # Smartwatches (12 items)
            {
                "name": "Apple Watch Series 9",
                "category": "Smartwatches",
                "brand": "Apple",
                "price": 41900,
                "discount": 7,
                "rating": 4.8,
                "stock": 25,
                "description": "S9 SiP chip, double tap gesture control, brighter Retina display, ECG & Blood Oxygen monitoring.",
                "image_url": "https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=600",
                "specs": {"display": "Always-On Retina", "sensors": "ECG, SpO2, Heart Rate", "water_resistant": "50m", "purpose": "Fitness"}
            },
            {
                "name": "Samsung Galaxy Watch6 LTE",
                "category": "Smartwatches",
                "brand": "Samsung",
                "price": 29999,
                "discount": 17,
                "rating": 4.6,
                "stock": 30,
                "description": "Sapphire Crystal display, Personalized HR Zones, Sleep Coaching, BIA Body Composition.",
                "image_url": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600",
                "specs": {"display": "1.5 inch Super AMOLED", "sensors": "BIA, ECG, SpO2", "connectivity": "LTE + Bluetooth", "purpose": "Fitness"}
            },
            {
                "name": "Amazfit GTR 4 Smartwatch",
                "category": "Smartwatches",
                "brand": "Amazfit",
                "price": 16999,
                "discount": 15,
                "rating": 4.5,
                "stock": 40,
                "description": "Dual-band GPS positioning, 150+ Sports Modes, 14-day battery life, HD AMOLED screen.",
                "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600",
                "specs": {"display": "1.43 inch AMOLED", "battery": "14 Days", "gps": "Dual-Band 6 Systems", "purpose": "Fitness"}
            },
            {
                "name": "Noise ColorFit Pro 5",
                "category": "Smartwatches",
                "brand": "Noise",
                "price": 3499,
                "discount": 60,
                "rating": 4.3,
                "stock": 70,
                "description": "1.85 inch AMOLED display, Bluetooth Calling, Rapid charge, SOS feature, 100+ watch faces.",
                "image_url": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600",
                "specs": {"display": "1.85 inch AMOLED", "calling": "BT Calling", "battery": "7 Days", "purpose": "Daily"}
            },
            {
                "name": "Fire-Boltt Phoenix Smartwatch",
                "category": "Smartwatches",
                "brand": "Fire-Boltt",
                "price": 1499,
                "discount": 80,
                "rating": 4.1,
                "stock": 100,
                "description": "1.3-inch touch screen with Bluetooth calling, SPO2 tracker, 120+ sports modes.",
                "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600",
                "specs": {"display": "1.3 inch HD", "calling": "BT Calling", "battery": "5 Days", "purpose": "Budget"}
            },
            {
                "name": "Apple Watch SE (2nd Gen)",
                "category": "Smartwatches",
                "brand": "Apple",
                "price": 27900,
                "discount": 7,
                "rating": 4.7,
                "stock": 28,
                "description": "Essential features to help you stay connected, active, healthy, and safe.",
                "image_url": "https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=600",
                "specs": {"display": "Retina Display", "sensors": "Crash Detection, Heart Rate", "purpose": "Fitness"}
            },
            {
                "name": "Samsung Galaxy Watch4 Classic",
                "category": "Smartwatches",
                "brand": "Samsung",
                "price": 12999,
                "discount": 65,
                "rating": 4.4,
                "stock": 50,
                "description": "Rotating physical bezel, WearOS powered by Samsung, Body Composition analysis.",
                "image_url": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600",
                "specs": {"display": "1.4 inch Super AMOLED", "bezel": "Rotating", "operating_system": "WearOS", "purpose": "Fitness"}
            },
            {
                "name": "Amazfit Pop 3R",
                "category": "Smartwatches",
                "brand": "Amazfit",
                "price": 3499,
                "discount": 40,
                "rating": 4.2,
                "stock": 65,
                "description": "Metallic round design, 1.43 inch HD AMOLED display, Bluetooth calling, 12-day battery.",
                "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600",
                "specs": {"display": "1.43 AMOLED", "battery": "12 Days", "purpose": "Daily"}
            },
            {
                "name": "boAt Wave Call 2",
                "category": "Smartwatches",
                "brand": "boAt",
                "price": 1399,
                "discount": 75,
                "rating": 4.1,
                "stock": 90,
                "description": "1.83 inch HD display smartwatch, Crest OS with live sports scores, 700+ active modes.",
                "image_url": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600",
                "specs": {"display": "1.83 HD", "calling": "BT Calling", "purpose": "Budget"}
            },
            {
                "name": "Garmin Forerunner 55",
                "category": "Smartwatches",
                "brand": "Amazfit",
                "price": 20990,
                "discount": 10,
                "rating": 4.8,
                "stock": 15,
                "description": "GPS running smartwatch with Garmin Coach training plan guidance and daily suggested workouts.",
                "image_url": "https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=600",
                "specs": {"display": "MIP Sunlight Readable", "battery": "14 Days", "gps": "High Precision", "purpose": "Fitness"}
            },
            {
                "name": "OnePlus Watch 2",
                "category": "Smartwatches",
                "brand": "OnePlus",
                "price": 24999,
                "discount": 10,
                "rating": 4.6,
                "stock": 22,
                "description": "Dual-engine architecture, 100-hour battery life in Smart Mode, Stainless Steel chassis.",
                "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600",
                "specs": {"display": "1.43 AMOLED Sapphire", "battery": "100 Hours", "operating_system": "Wear OS 4", "purpose": "Fitness"}
            },
            {
                "name": "Noise Halo Plus",
                "category": "Smartwatches",
                "brand": "Noise",
                "price": 4499,
                "discount": 50,
                "rating": 4.3,
                "stock": 45,
                "description": "Metallic finish round dial smartwatch, 1.46 inch AMOLED display, gesture control.",
                "image_url": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600",
                "specs": {"display": "1.46 AMOLED", "calling": "Tru Sync BT", "purpose": "Daily"}
            },

            # Shoes (12 items)
            {
                "name": "Nike Pegasus 40 Running Shoes",
                "category": "Shoes",
                "brand": "Nike",
                "price": 11895,
                "discount": 15,
                "rating": 4.7,
                "stock": 35,
                "description": "Responsive cushioning running shoes with React foam and dual Zoom Air units.",
                "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",
                "specs": {"type": "Running", "cushioning": "Nike React Foam", "color": "Red/Black", "purpose": "Fitness"}
            },
            {
                "name": "Nike Revolution 6 Next Nature",
                "category": "Shoes",
                "brand": "Nike",
                "price": 3695,
                "discount": 20,
                "rating": 4.3,
                "stock": 60,
                "description": "Comfortable road running shoes made with at least 20% recycled content by weight.",
                "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",
                "specs": {"type": "Running", "color": "Black", "purpose": "Fitness"}
            },
            {
                "name": "Adidas Ultraboost Light",
                "category": "Shoes",
                "brand": "Adidas",
                "price": 18999,
                "discount": 10,
                "rating": 4.8,
                "stock": 25,
                "description": "Lightest Ultraboost ever made with 30% lighter Light BOOST material and Primeknit+ upper.",
                "image_url": "https://images.unsplash.com/photo-1584735935682-2f2b69dff9d2?w=600",
                "specs": {"type": "Running", "cushioning": "Light BOOST", "color": "White", "purpose": "Fitness"}
            },
            {
                "name": "Adidas Runfalcon 3.0",
                "category": "Shoes",
                "brand": "Adidas",
                "price": 2799,
                "discount": 40,
                "rating": 4.2,
                "stock": 70,
                "description": "Versatile daily running shoes with Cloudfoam midsole for step-in comfort.",
                "image_url": "https://images.unsplash.com/photo-1584735935682-2f2b69dff9d2?w=600",
                "specs": {"type": "Running", "color": "Blue", "purpose": "Fitness"}
            },
            {
                "name": "Puma Velocity Nitro 2",
                "category": "Shoes",
                "brand": "Puma",
                "price": 8399,
                "discount": 30,
                "rating": 4.6,
                "stock": 40,
                "description": "All-in-one neutral running shoe for any distance with NITRO foam responsiveness.",
                "image_url": "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=600",
                "specs": {"type": "Running", "cushioning": "NITRO Foam", "color": "Black", "purpose": "Fitness"}
            },
            {
                "name": "Puma Smash v2 Sneakers",
                "category": "Shoes",
                "brand": "Puma",
                "price": 2499,
                "discount": 50,
                "rating": 4.3,
                "stock": 80,
                "description": "Tennis-inspired classic casual leather sneakers for daily lifestyle wear.",
                "image_url": "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=600",
                "specs": {"type": "Casual Sneakers", "material": "Leather", "color": "White", "purpose": "College"}
            },
            {
                "name": "Asics Gel-Nimbus 25",
                "category": "Shoes",
                "brand": "Puma",
                "price": 14399,
                "discount": 10,
                "rating": 4.9,
                "stock": 20,
                "description": "PureGEL technology and FF BLAST PLUS ECO cushioning for cloud-like running experience.",
                "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",
                "specs": {"type": "Running", "cushioning": "PureGEL", "color": "Blue", "purpose": "Fitness"}
            },
            {
                "name": "Nike Air Max SC",
                "category": "Shoes",
                "brand": "Nike",
                "price": 5995,
                "discount": 15,
                "rating": 4.5,
                "stock": 45,
                "description": "Heritage track look with visible Air cushioning and durable real & synthetic leather.",
                "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",
                "specs": {"type": "Casual Sneakers", "cushioning": "Max Air", "color": "Black/White", "purpose": "College"}
            },
            {
                "name": "Adidas Samba OG",
                "category": "Shoes",
                "brand": "Adidas",
                "price": 10999,
                "discount": 5,
                "rating": 4.8,
                "stock": 18,
                "description": "Timeless streetwear icon featuring full grain leather upper with suede overlays and gum rubber outsole.",
                "image_url": "https://images.unsplash.com/photo-1584735935682-2f2b69dff9d2?w=600",
                "specs": {"type": "Casual Sneakers", "material": "Leather & Suede", "color": "White/Black", "purpose": "College"}
            },
            {
                "name": "Puma Softride Enzo NXT",
                "category": "Shoes",
                "brand": "Puma",
                "price": 3299,
                "discount": 45,
                "rating": 4.3,
                "stock": 50,
                "description": "Softride EVA technology for extreme cushioning and all-day comfort.",
                "image_url": "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=600",
                "specs": {"type": "Running", "color": "Red", "purpose": "Fitness"}
            },
            {
                "name": "Under Armour Charged Assert 9",
                "category": "Shoes",
                "brand": "Under Armour",
                "price": 5099,
                "discount": 15,
                "rating": 4.4,
                "stock": 30,
                "description": "Charged Cushioning helps protect against impact, leather overlays add durable stability.",
                "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",
                "specs": {"type": "Running", "cushioning": "Charged Cushioning", "color": "Black", "purpose": "Fitness"}
            },
            {
                "name": "Nike Court Vision Low",
                "category": "Shoes",
                "brand": "Nike",
                "price": 4995,
                "discount": 10,
                "rating": 4.4,
                "stock": 55,
                "description": "Fastbreak style of 80s basketball combined with fast-paced culture of today's game.",
                "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",
                "specs": {"type": "Casual Sneakers", "color": "White", "purpose": "College"}
            },

            # Backpacks (10 items)
            {
                "name": "Wildcraft 44L College Laptop Backpack",
                "category": "Backpacks",
                "brand": "Wildcraft",
                "price": 2199,
                "discount": 40,
                "rating": 4.4,
                "stock": 75,
                "description": "Heavy-duty 44L capacity backpack with padded 15.6 inch laptop compartment and rain cover.",
                "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600",
                "specs": {"capacity": "44L", "laptop_fit": "15.6 inch", "color": "Black", "rain_cover": "Included", "purpose": "College"}
            },
            {
                "name": "American Tourister Valex 28L Backpack",
                "category": "Backpacks",
                "brand": "American Tourister",
                "price": 1299,
                "discount": 55,
                "rating": 4.3,
                "stock": 90,
                "description": "Ergonomic shoulder straps, internal organizer, water resistant fabric.",
                "image_url": "https://images.unsplash.com/photo-1622560480605-d83c853bc5c3?w=600",
                "specs": {"capacity": "28L", "laptop_fit": "14 inch", "color": "Blue", "purpose": "College"}
            },
            {
                "name": "Skybags Brat 30L College Backpack",
                "category": "Backpacks",
                "brand": "Skybags",
                "price": 1099,
                "discount": 60,
                "rating": 4.2,
                "stock": 100,
                "description": "Trendy graphic design college bag with 3 main compartments and bottle holder.",
                "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600",
                "specs": {"capacity": "30L", "color": "Red/Black", "purpose": "College"}
            },
            {
                "name": "Wildcraft Workpacks 30L Laptop Bag",
                "category": "Backpacks",
                "brand": "Wildcraft",
                "price": 1899,
                "discount": 35,
                "rating": 4.5,
                "stock": 50,
                "description": "Professional workpack with organizer and quick access zip pocket.",
                "image_url": "https://images.unsplash.com/photo-1622560480605-d83c853bc5c3?w=600",
                "specs": {"capacity": "30L", "laptop_fit": "15.6 inch", "color": "Black", "purpose": "Business"}
            },
            {
                "name": "Nike Brasilia Training Backpack 30L",
                "category": "Backpacks",
                "brand": "Nike",
                "price": 2495,
                "discount": 15,
                "rating": 4.6,
                "stock": 40,
                "description": "Durable polyester design built to hold gym gear and daily tech.",
                "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600",
                "specs": {"capacity": "30L", "color": "Black", "purpose": "Fitness"}
            },
            {
                "name": "Adidas Classic Badge of Sport Bag",
                "category": "Backpacks",
                "brand": "Adidas",
                "price": 1799,
                "discount": 20,
                "rating": 4.4,
                "stock": 60,
                "description": "Durable TPE-coated bottom with padded adjustable shoulder straps.",
                "image_url": "https://images.unsplash.com/photo-1622560480605-d83c853bc5c3?w=600",
                "specs": {"capacity": "27.5L", "color": "Black", "purpose": "College"}
            },
            {
                "name": "Puma Phase Backpack 22L",
                "category": "Backpacks",
                "brand": "Puma",
                "price": 999,
                "discount": 50,
                "rating": 4.1,
                "stock": 85,
                "description": "Lightweight daypack with bold Puma Archive logo printing.",
                "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600",
                "specs": {"capacity": "22L", "color": "Blue", "purpose": "College"}
            },
            {
                "name": "American Tourister Harlem 32L",
                "category": "Backpacks",
                "brand": "American Tourister",
                "price": 1699,
                "discount": 45,
                "rating": 4.4,
                "stock": 50,
                "description": "3 large compartments with secret security pocket and mesh back padding.",
                "image_url": "https://images.unsplash.com/photo-1622560480605-d83c853bc5c3?w=600",
                "specs": {"capacity": "32L", "laptop_fit": "15.6 inch", "color": "Black", "purpose": "College"}
            },
            {
                "name": "Skybags Techie 04 Anti-Theft Bag",
                "category": "Backpacks",
                "brand": "Skybags",
                "price": 2499,
                "discount": 30,
                "rating": 4.5,
                "stock": 35,
                "description": "Anti-theft hidden zippers with USB charging port and water resistant fabric.",
                "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600",
                "specs": {"capacity": "35L", "features": "USB Port, Anti-Theft", "color": "Grey", "purpose": "College"}
            },
            {
                "name": "Dell Gaming Backpack 17",
                "category": "Backpacks",
                "brand": "Dell",
                "price": 2999,
                "discount": 25,
                "rating": 4.7,
                "stock": 30,
                "description": "Weather-resistant laptop backpack designed specifically for up to 17-inch gaming laptops.",
                "image_url": "https://images.unsplash.com/photo-1622560480605-d83c853bc5c3?w=600",
                "specs": {"capacity": "38L", "laptop_fit": "17 inch", "color": "Black/Red", "purpose": "Gaming"}
            },

            # Home Appliances (10 items)
            {
                "name": "LG 260L 3 Star Double Door Refrigerator",
                "category": "Home Appliances",
                "brand": "LG",
                "price": 26990,
                "discount": 15,
                "rating": 4.5,
                "stock": 20,
                "description": "Smart Inverter Compressor, Multi Air Flow, Auto Smart Connect, Moist Balance Crisper.",
                "image_url": "https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?w=600",
                "specs": {"capacity": "260 Litres", "energy_rating": "3 Star", "compressor": "Smart Inverter", "purpose": "Daily"}
            },
            {
                "name": "Samsung 7 Kg 5 Star Fully Automatic Front Load Washing Machine",
                "category": "Home Appliances",
                "brand": "Samsung",
                "price": 29490,
                "discount": 20,
                "rating": 4.6,
                "stock": 18,
                "description": "Hygiene Steam cycle, Digital Inverter Technology, Diamond Drum, 1200 RPM.",
                "image_url": "https://images.unsplash.com/photo-1626806787461-102c1bfaaea1?w=600",
                "specs": {"capacity": "7 Kg", "energy_rating": "5 Star", "type": "Front Load", "rpm": "1200 RPM", "purpose": "Daily"}
            },
            {
                "name": "Whirlpool 190L 4 Star Direct Cool Single Door Refrigerator",
                "category": "Home Appliances",
                "brand": "Whirlpool",
                "price": 14990,
                "discount": 18,
                "rating": 4.3,
                "stock": 35,
                "description": "9 Hours cooling retention during power cuts, Insulated Capillary Technology.",
                "image_url": "https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?w=600",
                "specs": {"capacity": "190 Litres", "energy_rating": "4 Star", "purpose": "Budget"}
            },
            {
                "name": "LG 1.5 Ton 5 Star AI Dual Inverter Split AC",
                "category": "Home Appliances",
                "brand": "LG",
                "price": 44490,
                "discount": 22,
                "rating": 4.7,
                "stock": 15,
                "description": "Super Convertible 6-in-1 Cooling, HD Filter with Anti-Virus protection, 100% Copper.",
                "image_url": "https://images.unsplash.com/photo-1626806787461-102c1bfaaea1?w=600",
                "specs": {"tonnage": "1.5 Ton", "energy_rating": "5 Star", "type": "Split AC", "purpose": "Daily"}
            },
            {
                "name": "Samsung 28L Convection Microwave Oven",
                "category": "Home Appliances",
                "brand": "Samsung",
                "price": 11590,
                "discount": 25,
                "rating": 4.4,
                "stock": 25,
                "description": "Slim Fry technology, Curd making program, Ceramic Enamel cavity with 10 year warranty.",
                "image_url": "https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?w=600",
                "specs": {"capacity": "28 Litres", "type": "Convection", "features": "Slim Fry, Curd Maker", "purpose": "Daily"}
            },
            {
                "name": "LG 6.5 Kg 5 Star Smart Inverter Top Load Washer",
                "category": "Home Appliances",
                "brand": "LG",
                "price": 17490,
                "discount": 16,
                "rating": 4.4,
                "stock": 30,
                "description": "Smart Motion with TurboDrum and Smart Inverter Technology.",
                "image_url": "https://images.unsplash.com/photo-1626806787461-102c1bfaaea1?w=600",
                "specs": {"capacity": "6.5 Kg", "energy_rating": "5 Star", "type": "Top Load", "purpose": "Daily"}
            },
            {
                "name": "Philips Digital Air Fryer HD9252/90",
                "category": "Home Appliances",
                "brand": "Philips",
                "price": 8999,
                "discount": 30,
                "rating": 4.6,
                "stock": 40,
                "description": "Rapid Air Technology with up to 90% less fat, Touchscreen with 7 presets.",
                "image_url": "https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?w=600",
                "specs": {"capacity": "4.1 Litres", "power": "1400W", "type": "Air Fryer", "purpose": "Fitness"}
            },
            {
                "name": "Whirlpool 7.5 Kg Fully Automatic Top Load",
                "category": "Home Appliances",
                "brand": "Whirlpool",
                "price": 16490,
                "discount": 20,
                "rating": 4.3,
                "stock": 25,
                "description": "360 Bloomwash technology, In-built heater for hot water wash.",
                "image_url": "https://images.unsplash.com/photo-1626806787461-102c1bfaaea1?w=600",
                "specs": {"capacity": "7.5 Kg", "energy_rating": "5 Star", "purpose": "Daily"}
            },
            {
                "name": "LG 55 Inch 4K Ultra HD Smart OLED TV",
                "category": "Home Appliances",
                "brand": "LG",
                "price": 89990,
                "discount": 35,
                "rating": 4.9,
                "stock": 10,
                "description": "Self-lit OLED pixels, alpha 7 Gen 6 AI Processor 4K, Dolby Vision & Atmos.",
                "image_url": "https://images.unsplash.com/photo-1593784991095-a205069470b6?w=600",
                "specs": {"display": "55 inch OLED 4K", "refresh_rate": "120Hz", "sound": "40W Dolby Atmos", "purpose": "Gaming"}
            },
            {
                "name": "Samsung 43 Inch Crystal 4K Vivid Pro TV",
                "category": "Home Appliances",
                "brand": "Samsung",
                "price": 28990,
                "discount": 30,
                "rating": 4.5,
                "stock": 35,
                "description": "Crystal Processor 4K, PurColor, OTS Lite, Q-Symphony, Motion Xcelerator.",
                "image_url": "https://images.unsplash.com/photo-1593784991095-a205069470b6?w=600",
                "specs": {"display": "43 inch 4K UHD", "operating_system": "Tizen OS", "purpose": "Daily"}
            },

            # Clothing (16 items)
            {
                "name": "Levi's Men's 511 Slim Fit Jeans",
                "category": "Clothing",
                "brand": "Levi's",
                "price": 2699,
                "discount": 30,
                "rating": 4.5,
                "stock": 80,
                "description": "Classic modern slim fit denim jeans with stretch denim comfort.",
                "image_url": "https://images.unsplash.com/photo-1542272604-780c36856842?w=600",
                "specs": {"fit": "Slim Fit", "material": "99% Cotton 1% Elastane", "color": "Dark Blue", "purpose": "College"}
            },
            {
                "name": "Nike Sportswear Club Fleece Hoodie",
                "category": "Clothing",
                "brand": "Nike",
                "price": 3295,
                "discount": 15,
                "rating": 4.7,
                "stock": 50,
                "description": "Brushed-back fleece for a soft, warm feel with adjustable hood drawstring.",
                "image_url": "https://images.unsplash.com/photo-1556905055-8f358a7a47b2?w=600",
                "specs": {"type": "Hoodie", "color": "Black", "purpose": "College"}
            },
            {
                "name": "Adidas Essentials Polo T-Shirt",
                "category": "Clothing",
                "brand": "Adidas",
                "price": 1499,
                "discount": 35,
                "rating": 4.3,
                "stock": 90,
                "description": "Breathable pique fabric polo collar tee with embroidered 3-Stripes motif.",
                "image_url": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600",
                "specs": {"type": "Polo T-Shirt", "color": "Navy Blue", "purpose": "Daily"}
            },
            {
                "name": "Puma Graphic Men's T-Shirt",
                "category": "Clothing",
                "brand": "Puma",
                "price": 799,
                "discount": 50,
                "rating": 4.2,
                "stock": 100,
                "description": "100% cotton crew neck short sleeve casual graphic t-shirt.",
                "image_url": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600",
                "specs": {"type": "T-Shirt", "color": "White", "purpose": "College"}
            },
            {
                "name": "Under Armour Tech 2.0 Short Sleeve Tee",
                "category": "Clothing",
                "brand": "Under Armour",
                "price": 1699,
                "discount": 20,
                "rating": 4.6,
                "stock": 60,
                "description": "UA Tech fabric is quick-drying, ultra-soft and has a natural feel for workouts.",
                "image_url": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600",
                "specs": {"type": "Gym Workout Tee", "color": "Grey", "purpose": "Fitness"}
            },
            {
                "name": "Levi's Trucker Denim Jacket",
                "category": "Clothing",
                "brand": "Levi's",
                "price": 4999,
                "discount": 25,
                "rating": 4.8,
                "stock": 35,
                "description": "Original denim jacket icon since 1967, non-stretch denim with welt pockets.",
                "image_url": "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=600",
                "specs": {"type": "Jacket", "material": "100% Cotton Denim", "color": "Light Blue", "purpose": "College"}
            },
            {
                "name": "Nike Dri-FIT Training Shorts",
                "category": "Clothing",
                "brand": "Nike",
                "price": 1995,
                "discount": 10,
                "rating": 4.5,
                "stock": 70,
                "description": "Moisture-wicking Dri-FIT fabric keeps you dry and focused during intense workouts.",
                "image_url": "https://images.unsplash.com/photo-1556905055-8f358a7a47b2?w=600",
                "specs": {"type": "Shorts", "technology": "Dri-FIT", "color": "Black", "purpose": "Fitness"}
            },
            {
                "name": "Adidas Tiro 23 Track Pants",
                "category": "Clothing",
                "brand": "Adidas",
                "price": 2999,
                "discount": 30,
                "rating": 4.6,
                "stock": 55,
                "description": "Slim fit track pants with ankle zips and AEROREADY moisture management.",
                "image_url": "https://images.unsplash.com/photo-1542272604-780c36856842?w=600",
                "specs": {"type": "Track Pants", "color": "Black/White", "purpose": "Fitness"}
            },
            {
                "name": "Puma ESS Padded Winter Jacket",
                "category": "Clothing",
                "brand": "Puma",
                "price": 3999,
                "discount": 40,
                "rating": 4.5,
                "stock": 30,
                "description": "WarmCELL technology thermal insulation outerwear jacket with hood.",
                "image_url": "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=600",
                "specs": {"type": "Jacket", "color": "Olive Green", "purpose": "Daily"}
            },
            {
                "name": "Levi's Casual Cotton Chinos",
                "category": "Clothing",
                "brand": "Levi's",
                "price": 2299,
                "discount": 35,
                "rating": 4.4,
                "stock": 65,
                "description": "Stretch twill casual trousers perfect for smart casual dress code.",
                "image_url": "https://images.unsplash.com/photo-1542272604-780c36856842?w=600",
                "specs": {"type": "Chinos", "color": "Khaki", "purpose": "Business"}
            },
            {
                "name": "Nike Oversized Streetwear Tee",
                "category": "Clothing",
                "brand": "Nike",
                "price": 2195,
                "discount": 10,
                "rating": 4.6,
                "stock": 50,
                "description": "Heavyweight cotton drop shoulder oversized fit t-shirt.",
                "image_url": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600",
                "specs": {"fit": "Oversized", "color": "White", "purpose": "College"}
            },
            {
                "name": "Adidas Original Trefoil Sweatshirt",
                "category": "Clothing",
                "brand": "Adidas",
                "price": 3499,
                "discount": 25,
                "rating": 4.7,
                "stock": 40,
                "description": "French terry cotton iconic Trefoil logo crewneck sweater.",
                "image_url": "https://images.unsplash.com/photo-1556905055-8f358a7a47b2?w=600",
                "specs": {"type": "Sweatshirt", "color": "Red", "purpose": "College"}
            },
            {
                "name": "Puma Athletics Zip Hoodie",
                "category": "Clothing",
                "brand": "Puma",
                "price": 2499,
                "discount": 40,
                "rating": 4.3,
                "stock": 45,
                "description": "Full zip hoodie jacket with side pockets and ribbed cuffs.",
                "image_url": "https://images.unsplash.com/photo-1556905055-8f358a7a47b2?w=600",
                "specs": {"type": "Hoodie", "color": "Grey", "purpose": "Daily"}
            },
            {
                "name": "Under Armour Compression Top",
                "category": "Clothing",
                "brand": "Under Armour",
                "price": 2199,
                "discount": 15,
                "rating": 4.7,
                "stock": 35,
                "description": "Ultra-tight second-skin fit with HeatGear fabric to keep muscles warm.",
                "image_url": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600",
                "specs": {"type": "Compression", "color": "Black", "purpose": "Fitness"}
            },
            {
                "name": "Levi's Solid Linen Casual Shirt",
                "category": "Clothing",
                "brand": "Levi's",
                "price": 1999,
                "discount": 30,
                "rating": 4.4,
                "stock": 60,
                "description": "Breathable linen cotton blend button down casual shirt.",
                "image_url": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600",
                "specs": {"type": "Shirt", "color": "White", "purpose": "College"}
            },
            {
                "name": "Nike Dri-FIT Legend Fitness Tee",
                "category": "Clothing",
                "brand": "Nike",
                "price": 1395,
                "discount": 15,
                "rating": 4.4,
                "stock": 80,
                "description": "Standard fit gym tee with odor resistant finish.",
                "image_url": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600",
                "specs": {"type": "Gym Tee", "color": "Blue", "purpose": "Fitness"}
            }
        ]

        inserted_prods = []
        for pdata in products_data:
            cat_obj = cat_objs.get(pdata["category"])
            specs_json = json.dumps(pdata.get("specs", {}))
            
            p = Product(
                name=pdata["name"],
                description=pdata["description"],
                category=pdata["category"],
                category_id=cat_obj.id if cat_obj else None,
                brand=pdata["brand"],
                price=float(pdata["price"]),
                discount=float(pdata.get("discount", 0)),
                rating=float(pdata.get("rating", 4.3)),
                stock=int(pdata.get("stock", 40)),
                image_url=pdata["image_url"],
                specifications=specs_json
            )
            db_session.add(p)
            inserted_prods.append(p)

        db_session.commit()
        print(f"Successfully seeded {len(inserted_prods)} products across all categories.")

        # 4. Sample Reviews with Sentiment
        sample_comments = [
            ("Amazing performance and super fast! Totally worth the price.", 5.0),
            ("Good quality, but battery backup could have been slightly better.", 4.0),
            ("Expected better build quality for this price point. Average.", 3.0),
            ("Disappointed with the heating issue and terrible sound output.", 1.0),
            ("Best purchase I made this year! Top tier speed and fantastic screen.", 5.0),
            ("Works as described. No complaints so far.", 4.0),
            ("Poor camera quality in low light. Would not recommend.", 2.0)
        ]

        for idx, prod in enumerate(inserted_prods[:15]):
            comment, r_val = sample_comments[idx % len(sample_comments)]
            sentiment_lbl = analyze_sentiment(comment)
            rv = Review(
                product_id=prod.id,
                user_id=customer.id,
                rating=r_val,
                comment=comment,
                sentiment=sentiment_lbl
            )
            db_session.add(rv)

        db_session.commit()
        print("Seeded product reviews with NLP sentiment analysis labels.")

if __name__ == '__main__':
    seed_database()
