USE smart_shopping_db;

-- Seed Categories
INSERT INTO categories (id, name) VALUES 
(1, 'Smartphones'),
(2, 'Laptops'),
(3, 'Headphones'),
(4, 'Smartwatches'),
(5, 'Shoes'),
(6, 'Clothing'),
(7, 'Backpacks'),
(8, 'Home Appliances');

-- Seed Users (Passwords hashed for admin123 & customer123)
INSERT INTO users (id, name, email, password, role) VALUES
(1, 'Admin Administrator', 'admin@smartshop.com', 'pbkdf2:sha256:600000$p4P8J...adminhash...', 'ADMIN'),
(2, 'Rahul Sharma', 'customer@smartshop.com', 'pbkdf2:sha256:600000$c9P8J...customerhash...', 'CUSTOMER');

-- Seed Sample Products
INSERT INTO products (name, description, category, category_id, brand, price, discount, rating, stock, image_url, specifications) VALUES
('ASUS TUF Gaming F15', 'Powerful gaming laptop with 11th Gen Intel i5, RTX 3050 graphics, 144Hz FHD display.', 'Laptops', 2, 'ASUS', 64990, 12, 4.6, 35, 'https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=600', '{"ram": "16GB", "storage": "512GB SSD", "processor": "Intel i5 11th Gen", "display": "15.6 inch 144Hz", "gpu": "NVIDIA RTX 3050", "purpose": "Gaming"}'),
('Apple MacBook Air M2', 'Incredibly thin laptop with M2 chip, 13.6-inch Liquid Retina display, 18-hour battery life.', 'Laptops', 2, 'Apple', 94900, 8, 4.8, 20, 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600', '{"ram": "8GB", "storage": "256GB SSD", "processor": "Apple M2", "display": "13.6 inch Retina", "battery": "18 Hours", "purpose": "Programming"}'),
('Samsung Galaxy S23 FE', 'Flagship camera phone with 50MP OIS camera, Dynamic AMOLED 2X 120Hz, 4500mAh battery.', 'Smartphones', 1, 'Samsung', 49999, 28, 4.5, 50, 'https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=600', '{"ram": "8GB", "storage": "128GB", "camera": "50MP OIS", "battery": "4500mAh", "display": "6.4 inch AMOLED", "purpose": "Camera"}'),
('Sony WH-1000XM5 Wireless Headphones', 'Industry leading Noise Cancellation with 8 microphones, 30-hour battery life, speak-to-chat.', 'Headphones', 3, 'Sony', 29990, 14, 4.8, 30, 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600', '{"type": "Over-Ear", "anc": "Yes", "battery": "30 Hours", "bluetooth": "v5.2", "purpose": "Music"}'),
('Nike Pegasus 40 Running Shoes', 'Responsive cushioning running shoes with React foam and dual Zoom Air units.', 'Shoes', 5, 'Nike', 11895, 15, 4.7, 35, 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600', '{"type": "Running", "cushioning": "Nike React Foam", "color": "Red/Black", "purpose": "Fitness"}');
