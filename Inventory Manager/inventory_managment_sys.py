import mysql.connector
from tkinter import messagebox
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from datetime import date

# ---------------- DATABASE CONFIG ----------------
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',        # <-- change to your MySQL username
    'password': 'RAHUL123',        # <-- change to your MySQL password
    'database': 'inventory_db'
}

# ---------------- DATABASE CONNECTION ----------------
def connect_db():
    return mysql.connector.connect(**DB_CONFIG)

# ---------------- GUI ----------------
app = tb.Window(title="Inventory Management System", themename="darkly", size=(950, 550))

# ---------------- VARIABLES ----------------
name_var = tb.StringVar()
category_var = tb.StringVar()
quantity_var = tb.StringVar()
price_var = tb.StringVar()
supplier_var = tb.StringVar()
search_var = tb.StringVar()

# ---------------- FUNCTIONS ----------------
def fetch_data(search=""):
    """Fetch data from DB and display in table. Optional search by name/category."""
    for row in table.get_children():
        table.delete(row)
    conn = connect_db()
    cursor = conn.cursor()
    query = "SELECT * FROM products"
    params = ()
    if search:
        query += " WHERE name LIKE %s OR category LIKE %s"
        params = (f"%{search}%", f"%{search}%")
    cursor.execute(query, params)
    for row in cursor.fetchall():
        table.insert("", "end", values=row)
    conn.close()

def add_product():
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO products (name, category, quantity, price, supplier, added_date) VALUES (%s,%s,%s,%s,%s,%s)",
            (name_var.get(), category_var.get(), int(quantity_var.get()), float(price_var.get()),
             supplier_var.get(), date.today())
        )
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Product added successfully!")
        fetch_data()
        clear_fields()
    except Exception as e:
        messagebox.showerror("Error", f"Error adding product: {e}")

def delete_product():
    try:
        selected = table.selection()[0]
        product_id = table.item(selected)['values'][0]
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE product_id=%s", (product_id,))
        conn.commit()
        conn.close()
        messagebox.showinfo("Deleted", "Product deleted successfully!")
        fetch_data()
    except IndexError:
        messagebox.showwarning("Select", "Please select a product to delete")

def update_product():
    try:
        selected = table.selection()[0]
        product_id = table.item(selected)['values'][0]
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE products SET name=%s, category=%s, quantity=%s, price=%s, supplier=%s WHERE product_id=%s",
            (name_var.get(), category_var.get(), int(quantity_var.get()), float(price_var.get()), supplier_var.get(),
             product_id)
        )
        conn.commit()
        conn.close()
        messagebox.showinfo("Updated", "Product updated successfully!")
        fetch_data()
        clear_fields()
    except IndexError:
        messagebox.showwarning("Select", "Please select a product to update")

def search_product():
    fetch_data(search_var.get())

def clear_fields():
    name_var.set("")
    category_var.set("")
    quantity_var.set("")
    price_var.set("")
    supplier_var.set("")

def fill_fields(event):
    try:
        selected = table.selection()[0]
        data = table.item(selected)['values']
        name_var.set(data[1])
        category_var.set(data[2])
        quantity_var.set(data[3])
        price_var.set(data[4])
        supplier_var.set(data[5])
    except IndexError:
        pass

# ---------------- INPUT FRAME ----------------
frame = tb.Frame(app, padding=10)
frame.pack(side=TOP, fill=X)

tb.Label(frame, text="Name").grid(row=0, column=0, padx=5, pady=5)
tb.Entry(frame, textvariable=name_var).grid(row=0, column=1, padx=5, pady=5)

tb.Label(frame, text="Category").grid(row=0, column=2, padx=5, pady=5)
tb.Entry(frame, textvariable=category_var).grid(row=0, column=3, padx=5, pady=5)

tb.Label(frame, text="Quantity").grid(row=1, column=0, padx=5, pady=5)
tb.Entry(frame, textvariable=quantity_var).grid(row=1, column=1, padx=5, pady=5)

tb.Label(frame, text="Price").grid(row=1, column=2, padx=5, pady=5)
tb.Entry(frame, textvariable=price_var).grid(row=1, column=3, padx=5, pady=5)

tb.Label(frame, text="Supplier").grid(row=2, column=0, padx=5, pady=5)
tb.Entry(frame, textvariable=supplier_var).grid(row=2, column=1, padx=5, pady=5)

tb.Button(frame, text="Add", bootstyle="success", command=add_product).grid(row=2, column=2, padx=5, pady=5)
tb.Button(frame, text="Update", bootstyle="info", command=update_product).grid(row=2, column=3, padx=5, pady=5)
tb.Button(frame, text="Delete", bootstyle="danger", command=delete_product).grid(row=2, column=4, padx=5, pady=5)
tb.Button(frame, text="Clear", bootstyle="secondary", command=clear_fields).grid(row=2, column=5, padx=5, pady=5)

# ---------------- SEARCH FRAME ----------------
search_frame = tb.Frame(app, padding=5)
search_frame.pack(side=TOP, fill=X)
tb.Label(search_frame, text="Search by Name/Category").pack(side=LEFT, padx=5)
tb.Entry(search_frame, textvariable=search_var).pack(side=LEFT, padx=5)
tb.Button(search_frame, text="Search", bootstyle="primary", command=search_product).pack(side=LEFT, padx=5)
tb.Button(search_frame, text="Refresh", bootstyle="secondary", command=lambda: fetch_data("")).pack(side=LEFT, padx=5)

# ---------------- TABLE ----------------
table = tb.Treeview(app, show="headings", height=15)
columns = ["ID", "Name", "Category", "Quantity", "Price", "Supplier", "Added Date"]
table["columns"] = columns
for col in columns:
    table.heading(col, text=col)
    table.column(col, width=120, anchor=CENTER)

table.pack(fill=BOTH, expand=True)
table.bind("<<TreeviewSelect>>", fill_fields)

# ---------------- INITIAL DATA LOAD ----------------
fetch_data()

# ---------------- RUN APP ----------------
app.mainloop()
