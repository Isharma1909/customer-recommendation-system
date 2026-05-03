import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

print("Loading cleaned data...")

# -----------------------------------
# Load Cleaned Data
# -----------------------------------

df = pd.read_csv(
    "E:/Git/customer-recommendation-system/data/cleaned_data.csv"
)

print("Cleaned data loaded successfully")

# -----------------------------------
# RFM Analysis
# -----------------------------------

print("\nPerforming RFM Analysis...")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

snapshot_date = df["InvoiceDate"].max()

rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
    "Invoice": "nunique",
    "TotalPrice": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

print("\nTop 5 Customers RFM Data:")
print(rfm.head())

# -----------------------------------
# Create User-Item Matrix
# -----------------------------------

print("\nCreating Customer-Product Matrix...")

customer_product_matrix = df.pivot_table(
    index="CustomerID",
    columns="StockCode",
    values="Quantity",
    aggfunc="sum",
    fill_value=0
)

print("Customer-Product Matrix Created")

# -----------------------------------
# Calculate Cosine Similarity
# -----------------------------------

print("\nCalculating Customer Similarity...")

customer_similarity = cosine_similarity(
    customer_product_matrix
)

similarity_df = pd.DataFrame(
    customer_similarity,
    index=customer_product_matrix.index,
    columns=customer_product_matrix.index
)

print("Customer Similarity Matrix Created")

# -----------------------------------
# Recommendation Function
# -----------------------------------

def recommend_products(customer_id, top_n=5):
    # Find top similar customers
    similar_customers = similarity_df[
        customer_id
    ].sort_values(
        ascending=False
    )[1:6]  # excluding self

    similar_customer_ids = similar_customers.index.tolist()

    # Products bought by similar customers
    products_bought = df[
        df["CustomerID"].isin(similar_customer_ids)
    ]["StockCode"].value_counts()

    # Products already bought by target customer
    already_bought = df[
        df["CustomerID"] == customer_id
    ]["StockCode"].unique()

    # Remove already purchased products
    recommendations = products_bought[
        ~products_bought.index.isin(already_bought)
    ].head(top_n)

    return recommendations.index.tolist()

# -----------------------------------
# Generate Sample Recommendation
# -----------------------------------

sample_customer = customer_product_matrix.index[0]

print(f"\nRecommendations for Customer {sample_customer}:")

recommended_products = recommend_products(sample_customer)

print(recommended_products)

# -----------------------------------
# Save Recommendations for Multiple Customers
# -----------------------------------

print("\nGenerating recommendations for customers...")

results = []

for customer in customer_product_matrix.index[:100]:
    recs = recommend_products(customer)

    for product in recs:
        results.append([
            customer,
            product
        ])

rec_df = pd.DataFrame(
    results,
    columns=[
        "CustomerID",
        "RecommendedProduct"
    ]
)

rec_df.to_csv(
    "E:/Git/customer-recommendation-system/data/recommendations.csv",
    index=False
)

print("\nRecommendations saved successfully")
print("Project completed successfully")