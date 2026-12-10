# app/pipeline.py
import os
import pandas as pd
import ollama
from ollama import chat
from ollama import ChatResponse
from sqlalchemy import create_engine


def run_etl_pipeline():
    # 1. Extraction: Load raw unstructured data
    raw_data_path = "data/raw/raw_customer_feedback.csv"

    if not os.path.exists(raw_data_path):
        print(
            f"❌ Error: Raw file not found at {raw_data_path}. "
            "Run app/utils.py first!"
        )
        return

    print("📥 Extracting data from landing zone...")
    df = pd.read_csv(raw_data_path)
    #df = df1.head(2)

    # 2. Transformation: Connect to local Ollama AI
    print("🤖 Initializing native Ollama client (Llama 3.2)...")

    #client = ollama.Client(host="http://localhost:11434")

    categories = []
    urgencies = []

    print("🚀 Running AI classification and processing transformations...")

    for idx, row in df.iterrows():
        text = row["raw_text"]

        prompt = f"""
Analyze this customer message carefully:

"{text}"

Classify it into exactly ONE Category from this list:
[Delivery, Damaged Product, Billing, General Query, Technical Issue].

Assign an Urgency score from this list:
[Low, Medium, High].

Respond strictly in this exact format, with no extra text or explanations:
Category: <choice>
Urgency: <choice>
"""

        try:
            response: ChatResponse = chat(model='gpt-oss:20b-cloud', messages=[
                {
                      'role': 'user',
                      'content': prompt,
                      'thinking':'None'
                }],
                options={
                    "temperature": 0.0,
                },
                
                )




            # response = client.chat(
            #     model="llama3.2",
            #     messages=[
            #         {
            #             "role": "user",
            #             "content": prompt,
            #         }
            #     ],
            #     options={
            #         "temperature": 0.0,
            #     },
            # )

            ai_output = response.message.content.strip()

            # Parse the AI response
            cat = "General Query"
            urg = "Medium"

            for line in ai_output.splitlines():
                if line.startswith("Category:"):
                    cat = line.split(":", 1)[1].strip()
                elif line.startswith("Urgency:"):
                    urg = line.split(":", 1)[1].strip()

            # Validate model output against allowed values
            allowed_categories = {
                "Delivery",
                "Damaged Product",
                "Billing",
                "General Query",
                "Technical Issue",
            }

            allowed_urgencies = {"Low", "Medium", "High"}

            if cat not in allowed_categories:
                cat = "General Query"

            if urg not in allowed_urgencies:
                urg = "Medium"

        except Exception as e:
            print(
                f"⚠️ Warning processing row {idx}: {e}. "
                "Assigning fallbacks."
            )
            cat, urg = "General Query", "Medium"

        categories.append(cat)
        urgencies.append(urg)

        print(
            f"  Processed Ticket {row['ticket_id']} "
            f"-> [{cat} | Urgency: {urg}]"
        )

    # Add the computed dimensions to the DataFrame
    df["category"] = categories
    df["urgency"] = urgencies

    # 3. Loading: Write enriched dataset to SQLite
    print("💾 Connecting to analytical storage tier...")

    db_directory = "database"
    os.makedirs(db_directory, exist_ok=True)

    engine = create_engine(
        f"sqlite:///{db_directory}/analytics.db"
    )

    try:
        df.to_sql(
            "enriched_feedback",
            con=engine,
            if_exists="replace",
            index=False,
        )
        print(
            "✅ Success: Enriched structured data loaded to "
            "database/analytics.db!"
        )
    finally:
        engine.dispose()


if __name__ == "__main__":
    run_etl_pipeline()