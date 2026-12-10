# app/utils.py
import os
import pandas as pd

def generate_mock_feedback_data():
    """Generates raw, unstructured customer data simulating retail operations."""
    
    # Real-world customer tickets varying in length, tone, and intent
    feedbacks = [
        "My delivery for order #AK-8942 is delayed by 4 days now. This is ridiculous, cancel it.",
        "The package arrived completely broken and leaking out of the box. Extremely poor handling.",
        "Absolutely love the new product packaging! Super fast delivery to Bangalore.",
        "I noticed a double deduction on my credit card statement for my last billing cycle.",
        "Your web portal keeps logging me out and throwing a 502 bad gateway error on checkout.",
        "Are these products safe for children under 5 years old? Please provide details.",
        "The driver dropped the order at the wrong house. My neighbor had to bring it to me.",
        "Is there a bulk discount if our retail storefront buys 500 units of this item?"
    ]

    data = {
        "ticket_id": [f"TCK-{2026_000 + i}" for i in range(len(feedbacks))],
        "customer_id": [f"CUST-{5000 + i}" for i in range(len(feedbacks))],
        "raw_text": feedbacks,
        "timestamp": pd.date_range(start="2026-10-10 09:00:00", periods=len(feedbacks), freq="h").strftime("%Y-%m-%d %H:%M:%S")
    }

    df = pd.DataFrame(data)
    
    # Ensure the storage directory exists
    os.makedirs("data/raw", exist_ok=True)
    
    output_path = "data/raw/raw_customer_feedback.csv"
    df.to_csv(output_path, index=False)
    print(f"Success: Clean mock data framework generated at: {output_path}")

if __name__ == "__main__":
    generate_mock_feedback_data()
