import json
import chromadb
from chromadb.utils import embedding_functions
import os

# CONFIGURATION
JSON_FILE = "dummy_user_final_profile.json"
DB_PATH = "./chroma_db_final"
COLLECTION_NAME = "bio_rag_memory"

def build_database():
    
    # 1. Load the Data
    if not os.path.exists(JSON_FILE):
        print(f"Error: Could not find {JSON_FILE}")
        return

    with open(JSON_FILE, 'r') as f:
        data = json.load(f)
        print(f"Loaded Profile: {data.get('user_id', 'Unknown')}")

    # 2. Initialize ChromaDB
    client = chromadb.PersistentClient(path=DB_PATH)
    embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    # Reset Collection 
    try:
        client.delete_collection(name=COLLECTION_NAME)
    except:
        pass
    collection = client.create_collection(name=COLLECTION_NAME, embedding_function=embedding_func)

    documents = []
    metadatas = []
    ids = []
    
    seen_ids = {}

    # PART A: INDEX GENOMICS (Static Data)
    if "genomics" in data and "traits" in data["genomics"]:
        for item in data["genomics"]["traits"]:
            
            gene_symbol = item['gene']
            if gene_symbol in seen_ids:
                seen_ids[gene_symbol] += 1
                unique_id = f"gene_{gene_symbol}_{seen_ids[gene_symbol]}" 
            else:
                seen_ids[gene_symbol] = 1
                unique_id = f"gene_{gene_symbol}"

            # 2. Create the Text for AI
            text = f"Genetics: {item['category']} - {item['report_summary']}"
            
            # 3. Add to lists
            documents.append(text)
            metadatas.append({"source": "Genomics", "type": "Static", "gene": gene_symbol})
            ids.append(unique_id)

    # PART B: INDEX EPIGENETICS (Dynamic Data)
    if "epigenetics" in data:
        # Handle merged file structure variations
        epi = data["epigenetics"].get("insights", data["epigenetics"])
        
        # Insight 1: Aging
        if "biological_age_dnam" in epi:
            age_text = (f"Epigenetics (Aging): Chronological Age is {epi.get('chronological_age')}, "
                        f"but Biological Age is {epi.get('biological_age_dnam')}. "
                        f"This shows an Age Acceleration of {epi.get('age_acceleration')} years.")
            documents.append(age_text)
            metadatas.append({"source": "Epigenetics", "type": "Dynamic", "topic": "Aging"})
            ids.append("epi_aging")

        # Insight 2: Smoking
        if "smoking_interpretation" in epi:
            smoke_text = f"Epigenetics (Lifestyle): Smoking Status Analysis indicates {epi.get('smoking_interpretation')}."
            documents.append(smoke_text)
            metadatas.append({"source": "Epigenetics", "type": "Dynamic", "topic": "Smoking"})
            ids.append("epi_smoking")

    # 3. Save to Database
    if documents:
        collection.add(documents=documents, metadatas=metadatas, ids=ids)
        print(f"Database built with {len(documents)} knowledge chunks.")
    else:
        print("No documents were found to index.")

if __name__ == "__main__":
    build_database()