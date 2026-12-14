import sqlite3
import pandas as pd

conn = None
try:
    conn = sqlite3.connect("../db/lesson.db")
    conn.execute("PRAGMA foreign_keys = 1")

    query = """
    SELECT
        line_items.line_item_id,
        line_items.quantity,
        line_items.product_id,
        products.product_name,
        products.price
    FROM line_items
    JOIN products
      ON line_items.product_id = products.product_id;
    """

    df = pd.read_sql_query(query, conn)
    print("\n--- Initial DataFrame (First 5 rows) ---")
    print(df.head())

    df["total"] = df["quantity"] * df["price"]
    print("\n--- DataFrame with 'total' column (First 5 rows) ---")
    print(df.head())

    summary_df = (
        df.groupby("product_id")
        .agg(
            {
                "line_item_id": "count",
                "total": "sum",
                "product_name": "first",
            }
        )
        .sort_values(by="product_name")
    )

    print("\n--- Summary DataFrame (Sorted by product_name, First 5 rows) ---")
    print(summary_df.head())

    summary_df.to_csv("order_summary.csv", index=False)
    print("\nSaved summary to order_summary.csv successfully.")

except sqlite3.Error as e:
    print(f"Database error: {e}")
except Exception as e:
    print(f"Error: {e}")
finally:
    if conn is not None:
        conn.close()
        print("Database connection closed.")