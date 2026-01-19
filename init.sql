-- Sample database initialization script
-- Uncomment trong docker-compose.yml để tự động load data này

-- Create users table
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    full_name VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT true
);

-- Create products table
CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    stock_quantity INTEGER DEFAULT 0,
    category VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create orders table
CREATE TABLE IF NOT EXISTS orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    total_amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create order_items table
CREATE TABLE IF NOT EXISTS order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL
);

-- Insert sample users
INSERT INTO users (username, email, full_name) VALUES
('john_doe', 'john@example.com', 'John Doe'),
('jane_smith', 'jane@example.com', 'Jane Smith'),
('bob_wilson', 'bob@example.com', 'Bob Wilson'),
('alice_brown', 'alice@example.com', 'Alice Brown'),
('charlie_davis', 'charlie@example.com', 'Charlie Davis');

-- Insert sample products
INSERT INTO products (name, description, price, stock_quantity, category) VALUES
('Laptop Dell XPS 13', 'High-performance laptop', 1299.99, 50, 'Electronics'),
('iPhone 15 Pro', 'Latest iPhone model', 999.99, 100, 'Electronics'),
('Samsung Galaxy S24', 'Flagship Samsung phone', 899.99, 80, 'Electronics'),
('MacBook Pro 14"', 'Apple laptop', 1999.99, 30, 'Electronics'),
('iPad Air', 'Tablet device', 599.99, 60, 'Electronics'),
('AirPods Pro', 'Wireless earbuds', 249.99, 200, 'Accessories'),
('Magic Mouse', 'Apple mouse', 79.99, 150, 'Accessories'),
('USB-C Cable', 'Charging cable', 19.99, 500, 'Accessories'),
('Laptop Bag', 'Premium laptop bag', 49.99, 100, 'Accessories'),
('Wireless Keyboard', 'Bluetooth keyboard', 89.99, 120, 'Accessories');

-- Insert sample orders
INSERT INTO orders (user_id, total_amount, status) VALUES
(1, 1299.99, 'completed'),
(2, 1999.99, 'completed'),
(3, 1249.98, 'pending'),
(1, 749.98, 'completed'),
(4, 899.99, 'shipped'),
(5, 329.98, 'completed'),
(2, 169.98, 'pending');

-- Insert sample order items
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
-- Order 1
(1, 1, 1, 1299.99),
-- Order 2
(2, 4, 1, 1999.99),
-- Order 3
(3, 2, 1, 999.99),
(3, 6, 1, 249.99),
-- Order 4
(4, 5, 1, 599.99),
(4, 9, 3, 49.99),
-- Order 5
(5, 3, 1, 899.99),
-- Order 6
(6, 6, 1, 249.99),
(6, 8, 4, 19.99),
-- Order 7
(7, 10, 1, 89.99),
(7, 8, 4, 19.99);

-- Create some indexes for better performance
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_orders_user_id ON orders(user_id);
CREATE INDEX idx_orders_status ON orders(status);
CREATE INDEX idx_order_items_order_id ON order_items(order_id);
CREATE INDEX idx_order_items_product_id ON order_items(product_id);
