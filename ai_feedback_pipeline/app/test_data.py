# # app/check_database.py

# import os
# import pandas as pd
# from sqlalchemy import create_engine, inspect, text

# # Database configuration
# DB_PATH = "database/analytics.db"
# TABLE_NAME = "enriched_feedback"


# def check_database():
#     if not os.path.exists(DB_PATH):
#         print(f"❌ Database not found: {DB_PATH}")
#         print("Run your ETL pipeline first.")
#         return

#     # Connect using SQLAlchemy
#     engine = create_engine(f"sqlite:///{DB_PATH}")

#     try:
#         print("🔍 Connecting to SQLite database using SQLAlchemy...")

#         # Check if the table exists
#         inspector = inspect(engine)

#         if not inspector.has_table(TABLE_NAME):
#             print(f"❌ Table '{TABLE_NAME}' not found.")
#             return

#         # Read all rows from the table
#         query = text(f'SELECT * FROM "{TABLE_NAME}"')

#         with engine.connect() as connection:
#             df = pd.read_sql_query(query, connection)

#         # Display database information
#         print("\n✅ Database connected successfully!")
#         print(f"📊 Total rows: {len(df)}")
#         print(f"📋 Total columns: {len(df.columns)}")

#         # Print every row without truncation
#         print("\n========== ALL DATABASE ROWS ==========\n")

#         if df.empty:
#             print("The table contains no rows.")
#         else:
#             print(df.to_string(index=False))

#         # Category summary
#         if "category" in df.columns:
#             print("\n========== CATEGORY SUMMARY ==========\n")
#             print(df["category"].value_counts().to_string())

#         # Urgency summary
#         if "urgency" in df.columns:
#             print("\n========== URGENCY SUMMARY ==========\n")
#             print(df["urgency"].value_counts().to_string())

#     except Exception as e:
#         print(f"❌ Error reading database: {e}")

#     finally:
#         engine.dispose()


# if __name__ == "__main__":
#     check_database()




# import psycopg2

# conn = psycopg2.connect("dbname=database/analytics.db", port)
# cur = conn.cursor()

# cur.execute("SELECT * FROM enriched_feedback")

# for row in cur.fetchall():
#     print(row)

# cur.close()
# conn.close()


from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///database/analytics.db")

with engine.connect() as conn:
    result = conn.execute(text("SELECT * FROM enriched_feedback"))
    for row in result:
        print(row)