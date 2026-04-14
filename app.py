print("🚀 Program started")

try:
    from sentence_transformers import SentenceTransformer
    import numpy as np

    print("✅ Libraries loaded")

    # Load model
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("✅ Model loaded")

    documents = [
        "Machine learning is a subset of artificial intelligence",
        "Python is widely used for AI and data science",
        "Deep learning uses neural networks",
        "Java is used for backend development",
        "Artificial intelligence is the future technology"
    ]

    doc_embeddings = model.encode(documents)
    print("✅ Embeddings created")

    def semantic_search(query, top_k=3):
        query_embedding = model.encode([query])[0]
        similarities = np.dot(doc_embeddings, query_embedding)
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        return [(documents[i], similarities[i]) for i in top_indices]

    while True:
        query = input("Enter your search query (or type 'exit'): ")

        if query.lower() == "exit":
            break

        results = semantic_search(query)

        print("\nTop Results:")
        for res, score in results:
            print(f"- {res} (score: {score:.4f})")

except Exception as e:
    print("❌ ERROR OCCURRED:")
    print(e)

input("\nPress Enter to exit...")