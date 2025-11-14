import sqlite3
import pandas as pd

def run_complex_query():
    # Connect to database
    conn = sqlite3.connect('ecommerce.db')
    
    print("🚀 RUNNING COMPLEX SQL QUERY - JOINING 5 TABLES")
    print("=" * 80)
    
    # Complex SQL query joining multiple tables
    query = """
    SELECT 
        c.customer_id,
        c.name AS customer_name,
        c.country,
        COUNT(DISTINCT o.order_id) AS total_orders,
        ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_spent,
        ROUND(AVG(r.rating), 2) AS avg_rating,
        GROUP_CONCAT(DISTINCT p.category) AS categories_purchased,
        MAX(o.order_date) AS last_order_date
    FROM customers c
    LEFT JOIN orders o ON c.customer_id = o.customer_id
    LEFT JOIN order_items oi ON o.order_id = oi.order_id
    LEFT JOIN products p ON oi.product_id = p.product_id
    LEFT JOIN reviews r ON c.customer_id = r.customer_id AND p.product_id = r.product_id
    GROUP BY c.customer_id, c.name, c.country
    HAVING total_orders > 0
    ORDER BY total_spent DESC
    LIMIT 10
    """
    
    # Execute query and display results
    df = pd.read_sql_query(query, conn)
    
    print("TOP 10 CUSTOMERS BY SPENDING")
    print("=" * 80)
    print(df.to_string(index=False))
    
    # Additional analysis: Product performance
    print("\n\n📈 PRODUCT PERFORMANCE ANALYSIS")
    print("=" * 80)
    
    product_query = """
    SELECT 
        p.product_id,
        p.product_name,
        p.category,
        p.price,
        SUM(oi.quantity) AS total_units_sold,
        ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue,
        ROUND(AVG(r.rating), 2) AS avg_rating,
        COUNT(r.review_id) AS review_count
    FROM products p
    LEFT JOIN order_items oi ON p.product_id = oi.product_id
    LEFT JOIN reviews r ON p.product_id = r.product_id
    GROUP BY p.product_id, p.product_name, p.category, p.price
    HAVING total_units_sold > 0
    ORDER BY total_revenue DESC
    LIMIT 10
    """
    
    product_df = pd.read_sql_query(product_query, conn)
    print(product_df.to_string(index=False))
    
    # One more analysis: Monthly sales
    print("\n\n📅 MONTHLY SALES REPORT")
    print("=" * 80)
    
    monthly_query = """
    SELECT 
        strftime('%Y-%m', o.order_date) AS month,
        COUNT(DISTINCT o.order_id) AS total_orders,
        ROUND(SUM(oi.quantity * oi.unit_price), 2) AS monthly_revenue,
        COUNT(DISTINCT o.customer_id) AS unique_customers
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY strftime('%Y-%m', o.order_date)
    ORDER BY month DESC
    """
    
    monthly_df = pd.read_sql_query(monthly_query, conn)
    print(monthly_df.to_string(index=False))
    
    conn.close()
    print("\n🎉 EXERCISE COMPLETED SUCCESSFULLY!")
    print("✅ Synthetic data generated")
    print("✅ Database created and populated") 
    print("✅ Complex SQL queries executed")
    print("✅ Multiple tables joined and analyzed")

if __name__ == "__main__":
    run_complex_query()