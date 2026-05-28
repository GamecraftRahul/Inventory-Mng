-- Create database
CREATE DATABASE IF NOT EXISTS inventory_db;

-- Use the database
USE inventory_db;

-- Create products table
CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    quantity INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    supplier VARCHAR(100),
    added_date DATE NOT NULL
);

-- Insert some sample data
INSERT INTO products (name, category, quantity, price, supplier, added_date) VALUES
('Laptop', 'Electronics', 15, 55000.00, 'TechWorld', '2025-11-01'),
('Smartphone', 'Electronics', 40, 15000.00, 'GadgetHub', '2025-11-02'),
('Chair', 'Furniture', 20, 1200.00, 'FurniCo', '2025-11-01'),
('Notebook', 'Stationery', 100, 25.50, 'OfficeMart', '2025-11-03'),
('Pen', 'Stationery', 200, 10.00, 'OfficeMart', '2025-11-03');
