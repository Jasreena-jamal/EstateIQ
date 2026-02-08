import pandas as pd
import google.genai as genai
import os

os.environ["GOOGLE_API_KEY"] = "AIzaSyCr9KIhevBVQw3rzVk_k5VVR6AkROkcPsU"

client = genai.Client()


csv_path = "data/clean_dld_transactions.csv"
df = pd.read_csv(csv_path)

columns_to_use = [
    "area_name_en",
    "property_type_en", 
    "property_sub_type_en",
    "actual_worth", 
    "meter_sale_price", 
    "procedure_area",
    "nearest_metro_en",
    "rooms_en"
]
df = df[columns_to_use]

def get_relevant_rows(question, top_n=10):
    """
    Filters dataset to only relevant rows mentioned in the question.
    If no specific area mentioned, returns top N rows by transaction count.
    """
    relevant_rows = []
    for area in df["area_name_en"].unique():
        if area.lower() in question.lower():
            relevant_rows.append(df[df["area_name_en"] == area])

    if relevant_rows:
        filtered_df = pd.concat(relevant_rows)
    else:
        top_areas = df.groupby('area_name_en')['actual_worth'].count().sort_values(ascending=False).head(top_n).index
        filtered_df = df[df["area_name_en"].isin(top_areas)]

    return filtered_df.head(50) 


def ask_gemini(question):
    context_df = get_relevant_rows(question)
    context_text = context_df.to_string(index=False)

    prompt = f"""You are a real estate expert AI in Dubai. Use the data below to answer the user's question as accurately as possible.

Data:
{context_text}

Question: {question}
Answer:"""

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )

    return response.text


def _run_cli():
    print("EstateIQ Gemini Agent Ready! Type a question or 'exit'.")
    while True:
        query = input("\nUser: ")
        if query.lower() in ["exit", "quit"]:
            break
        answer = ask_gemini(query)
        print("\nEstateIQ:", answer)


if __name__ == "__main__":
    _run_cli()
