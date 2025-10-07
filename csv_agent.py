# csv_agent.py

import pandas as pd

# Load dataset (place your CSV in /data/ folder)
df = pd.read_csv("data/Global_Superstore.csv", encoding='latin1')

# Define simple CSV-based query handler
def handle_csv_query(query: str):
    query = query.lower()

    if "total sales by state" in query:
        result = df.groupby('State')['Sales'].sum().sort_values(ascending=False)
        return result

    elif "top customers" in query:
        result = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(10)
        return result

    elif "total profit by category" in query:
        result = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
        return result

    elif "most sold products" in query:
        result = df['Product Name'].value_counts().head(10)
        return result
    elif "average discount by category" in query:
        result = df.groupby('Category')['Discount'].mean()
        return result


    else:
        return "Sorry, this query is not supported yet in CSV agent."


# For standalone testing
if __name__ == "__main__":
    print("Ask CSV query (type 'q' to quit):")
    while True:
        q = input("Query: ")
        if q.lower() == 'q':
            break
        print(handle_csv_query(q))
