import sqlite3
import csv
import os

def create_database():
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    
    print("Creating database tables...")
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            signup_date DATE NOT NULL,
            country TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            stock_quantity INTEGER NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date DATE NOT NULL,
            total_amount REAL NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders (order_id),
            FOREIGN KEY (product_id) REFERENCES products (product_id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reviews (
            review_id INTEGER PRIMARY KEY,
            product_id INTEGER NOT NULL,
            customer_id INTEGER NOT NULL,
            rating INTEGER NOT NULL,
            review_text TEXT NOT NULL,
            review_date DATE NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products (product_id),
            FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
        )
    ''')
    
    conn.commit()
    print("✅ Database tables created successfully!")
    return conn

def import_csv_to_database(conn):
    cursor = conn.cursor()
    
    print("Importing customers data...")
    with open('customers.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute('''
                INSERT OR REPLACE INTO customers (customer_id, name, email, signup_date, country)
                VALUES (?, ?, ?, ?, ?)
            ''', (row['customer_id'], row['name'], row['email'], row['signup_date'], row['country']))
    
    print("Importing products data...")
    with open('products.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute('''
                INSERT OR REPLACE INTO products (product_id, product_name, category, price, stock_quantity)
                VALUES (?, ?, ?, ?, ?)
            ''', (row['product_id'], row['product_name'], row['category'], row['price'], row['stock_quantity']))
    
    print("Importing orders data...")
    with open('orders.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute('''
                INSERT OR REPLACE INTO orders (order_id, customer_id, order_date, total_amount, status)
                VALUES (?, ?, ?, ?, ?)
            ''', (row['order_id'], row['customer_id'], row['order_date'], row['total_amount'], row['status']))
    
    print("Importing order items data...")
    with open('order_items.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute('''
                INSERT OR REPLACE INTO order_items (order_item_id, order_id, product_id, quantity, unit_price)
                VALUES (?, ?, ?, ?, ?)
            ''', (row['order_item_id'], row['order_id'], row['product_id'], row['quantity'], row['unit_price']))
    
    print("Importing reviews data...")
    with open('reviews.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute('''
                INSERT OR REPLACE INTO reviews (review_id, product_id, customer_id, rating, review_text, review_date)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (row['review_id'], row['product_id'], row['customer_id'], row['rating'], row['review_text'], row['review_date']))
    
    conn.commit()
    print("✅ All data imported successfully!")

def verify_data(conn):
    cursor = conn.cursor()
    
    tables = ['customers', 'products', 'orders', 'order_items', 'reviews']
    for table in tables:
        cursor.execute(f'SELECT COUNT(*) FROM {table}')
        count = cursor.fetchone()[0]
        print(f"📊 {table}: {count} records")
    
    conn.close()

if __name__ == "__main__":
    conn = create_database()
    import_csv_to_database(conn)
    verify_data(conn)
    print("🎉 Database setup completed!")