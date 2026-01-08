import chromadb
from chromadb.utils import embedding_functions

# 1️⃣ Create a ChromaDB client (local, in-memory)
client = chromadb.Client()

# 2️⃣ Choose a local embedding model
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# 3️⃣ Create or load a collection (vector database)
collection = client.get_or_create_collection(
    name="knowledge_base",
    embedding_function=embedding_function
)

# 4️⃣ Load documents into the vector database (only once)
def load_knowledge():
    documents = [
        "Crime analysis helps identify crime hotspots and patterns.",
        "Night-time crimes are often higher due to reduced visibility.",
        "Statistical analysis helps validate crime trends.",
        "GIS tools are used for spatial crime analysis.",
        "AI decision systems assist policymakers using data."
    ]

    for i, doc in enumerate(documents):
        collection.add(
            documents=[doc],
            ids=[str(i)]
        )

# 5️⃣ Retrieve relevant knowledge based on user query
def retrieve_knowledge(query):
    results = collection.query(
        query_texts=[query],
        n_results=2
    )
    return results["documents"][0]
