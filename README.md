# 📦 Inventory Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange?style=for-the-badge&logo=mysql)
![ttkbootstrap](https://img.shields.io/badge/ttkbootstrap-Modern_GUI-success?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)

A modern **Inventory Management System** developed using **Python, ttkbootstrap (Tkinter), and MySQL** to efficiently manage products, stock levels, suppliers, and inventory records through a user-friendly desktop interface.

</div>

---

# 📖 Overview

The **Inventory Management System** is a desktop application designed to simplify inventory tracking for small businesses, shops, warehouses, and educational purposes. It enables users to perform complete CRUD operations on inventory records while maintaining data securely in a MySQL database.

The application provides a modern graphical interface powered by **ttkbootstrap**, making inventory management simple and efficient.

---

# ✨ Features

- 🔐 MySQL Database Integration
- ➕ Add New Products
- ✏ Update Existing Products
- 🗑 Delete Products
- 📋 View Inventory Records
- 🔍 Search Products
- 📦 Manage Product Categories
- 💰 Product Price Management
- 🔢 Quantity Tracking
- 🚚 Supplier Information
- 📅 Automatic Date Recording
- 🖥 Modern Dark Theme GUI
- ⚡ Real-time Data Refresh

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend Programming |
| ttkbootstrap | Modern GUI Framework |
| Tkinter | GUI Components |
| MySQL | Database |
| mysql-connector-python | Database Connectivity |

---

# 📂 Project Structure

```text
Inventory-Mng-main/
│
├── Inventory Manager/
│   ├── inventory_managment_sys.py
│   └── inventory_managment_sys.sql
│
├── README.md
└── .gitignore
```

---

# ⚙ Installation

## 1. Clone Repository

```bash
git clone https://github.com/GamecraftRahul/Inventory-Mng.git
```

---

## 2. Navigate to Project

```bash
cd Inventory-Mng-main
```

---

## 3. Install Required Libraries

```bash
pip install mysql-connector-python
pip install ttkbootstrap
```

---

## 4. Create Database

Open MySQL and execute:

```text
Inventory Manager/inventory_managment_sys.sql
```

This script will create:

- Database
- Products Table
- Required Inventory Structure

---

## 5. Configure Database

Open:

```python
inventory_managment_sys.py
```

Modify the database configuration:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_PASSWORD",
    "database": "inventory_db"
}
```

---

## 6. Run the Application

```bash
python inventory_managment_sys.py
```

---

# 🗄 Database Structure

## Products Table

| Field | Description |
|---------|-------------|
| Product ID | Primary Key |
| Name | Product Name |
| Category | Product Category |
| Quantity | Available Stock |
| Price | Product Price |
| Supplier | Supplier Name |
| Added Date | Record Creation Date |

---

# 🚀 Application Workflow

```text
Start
   │
   ▼
Connect to Database
   │
   ▼
Load Inventory
   │
   ▼
Dashboard
   │
   ├── Add Product
   ├── Update Product
   ├── Delete Product
   ├── Search Product
   └── View Inventory
   │
   ▼
Save Changes to MySQL
```

---

# 📸 Core Modules

## 📦 Product Management

- Add Products
- Update Products
- Delete Products
- View Product Details

---

## 🔍 Search Module

- Search by Product Name
- Search by Category

---

## 💾 Database Module

- MySQL Connection
- CRUD Operations
- Data Persistence

---

## 🎨 User Interface

- Modern ttkbootstrap Theme
- Responsive Layout
- Interactive Tables
- Easy Navigation

---

# 🚀 Future Enhancements

- 📊 Inventory Dashboard
- 📈 Stock Analytics
- 📉 Sales Reports
- 📦 Barcode Scanner Support
- 🖨 Invoice Generation
- 📤 Export to Excel/PDF
- 🔐 User Authentication
- 👥 Multi-user Support
- ☁ Cloud Database Integration
- 🌙 Dark/Light Theme Switching
- 📧 Low Stock Email Alerts
- 📱 Mobile Companion App

---

# 🤖 AI Enhancements

Future AI-powered capabilities include:

- 🤖 Smart Stock Prediction
- 📉 Demand Forecasting
- 📦 Automatic Reorder Suggestions
- 💬 AI Inventory Assistant
- 🧠 Product Categorization using AI
- 📊 Intelligent Business Analytics
- 📈 Sales Trend Prediction
- 📷 AI Barcode & Image Recognition
- 🎤 Voice-based Inventory Management
- 🌐 Multi-language AI Assistant
- 🔔 Predictive Low Stock Alerts
- 📑 AI-generated Inventory Reports

---

# 🌍 Project Scope

This project can be expanded into:

- Retail Shop Inventory System
- Supermarket Management
- Warehouse Management
- Pharmacy Inventory
- Library Inventory
- Manufacturing Stock Control
- E-commerce Inventory Management
- Enterprise ERP Module
- Cloud Inventory Platform
- AI-powered Smart Inventory Solution

---

# 🎓 Learning Outcomes

This project demonstrates practical knowledge of:

- Python Programming
- Object-Oriented Programming
- GUI Development using ttkbootstrap
- MySQL Database Design
- CRUD Operations
- Database Connectivity
- Desktop Application Development
- Inventory Management Concepts

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Push your branch
5. Submit a Pull Request

---

# 📄 License

This project is developed for educational and learning purposes.

---

# ⭐ Support

If you found this project useful:

- ⭐ Star this repository
- 🍴 Fork the project
- 🛠 Contribute improvements
- 📢 Share with others

---

<div align="center">

## ⭐ Thank You for Visiting ⭐

**Efficient Inventory Management Starts Here! 📦🚀**

</div>
