from app.services.query_transformer import transform_query


queries = [
    "Does this candidate know Python?",
    "What machine learning experience does the candidate have?",
    "Does the candidate have experience with databases?"
]


print("\n========== QUERY TRANSFORMATION ==========\n")


for query in queries:

    print("Original query:")
    print(query)

    print("\nTransforming...")

    transformed = transform_query(query)

    print("\nTransformed query:")
    print(transformed)

    print("\n" + "-" * 50 + "\n")
