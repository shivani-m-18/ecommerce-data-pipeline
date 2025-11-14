import csv
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

def generate_customers(num_customers=50):
    customers = []
    for i in range(1, num_customers + 1):
        customers.append({
            'customer_id': i,
            'name': fake.name(),
            'email': fake.email(),
            'signup_date': fake.date_between(start_date='-2y', end_date='today'),
            'country': fake.country()
        })
    return customers

def generate_products(num_products=20):
    categories = ['Electronics', 'Clothing', 'Books', 'Home', 'Sports']
    products = []
    for i in range(1, num_products + 1):
        products.append({
            'product_id': i,
            'product_name': fake.word().title() + ' ' + fake.word().title(),
            'category': random.choice(categories),
            'price': round(random.uniform(10, 500), 2),
            'stock_quantity': random.randint(10, 100)
        })
    return products

def generate_orders(num_orders=100, num_customers=50):
    orders = []
    for i in range(1, num_orders + 1):
        orders.append({
            'order_id': i,
            'customer_id': random.randint(1, num_customers),
            'order_date': fake.date_between(start_date='-1y', end_date='today'),
            'total_amount': round(random.uniform(20, 1000), 2),
            'status': random.choice(['completed', 'pending', 'shipped'])
        })
    return orders

def generate_order_items(num_orders=100, num_products=20):
    order_items = []
    item_id = 1
    for order_id in range(1, num_orders + 1):
        num_items = random.randint(1, 5)
        for _ in range(num_items):
            product_id = random.randint(1, num_products)
            quantity = random.randint(1, 3)
            unit_price = round(random.uniform(5, 200), 2)
            order_items.append({
                'order_item_id': item_id,
                'order_id': order_id,
                'product_id': product_id,
                'quantity': quantity,
                'unit_price': unit_price
            })
            item_id += 1
    return order_items

def generate_reviews(num_reviews=150, num_customers=50, num_products=20):
    reviews = []
    for i in range(1, num_reviews + 1):
        reviews.append({
            'review_id': i,
            'product_id': random.randint(1, num_products),
            'customer_id': random.randint(1, num_customers),
            'rating': random.randint(1, 5),
            'review_text': fake.text(max_nb_chars=100),
            'review_date': fake.date_between(start_date='-1y', end_date='today')
        })
    return reviews

# Generate and save data
print("Generating synthetic ecommerce data...")

customers = generate_customers()
products = generate_products()
orders = generate_orders()
order_items = generate_order_items()
reviews = generate_reviews()

# Save to CSV files
def save_to_csv(data, filename, fieldnames):
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

save_to_csv(customers, 'customers.csv', ['customer_id', 'name', 'email', 'signup_date', 'country'])
save_to_csv(products, 'products.csv', ['product_id', 'product_name', 'category', 'price', 'stock_quantity'])
save_to_csv(orders, 'orders.csv', ['order_id', 'customer_id', 'order_date', 'total_amount', 'status'])
save_to_csv(order_items, 'order_items.csv', ['order_item_id', 'order_id', 'product_id', 'quantity', 'unit_price'])
save_to_csv(reviews, 'reviews.csv', ['review_id', 'product_id', 'customer_id', 'rating', 'review_text', 'review_date'])

print("✅ Data generated successfully!")
print("📁 Files created: customers.csv, products.csv, orders.csv, order_items.csv, reviews.csv")