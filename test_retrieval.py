from app.retrieval.retriever import (
    EnterpriseRetriever
)

retriever = EnterpriseRetriever()

query = "What is the the name of the project?"

results = retriever.retrieve(
    query=query,
    top_k=3
)

print("\nQUERY:\n")
print(query)

print("\nRETRIEVED RESULTS:\n")

documents = results["documents"][0]

metadatas = results["metadatas"][0]

for idx, doc in enumerate(documents):

    print(f"\nRESULT {idx+1}")
    print("-" * 50)

    print(doc[:1000])

    print("\nMETADATA:")
    print(metadatas[idx])