BIO-RAG MODULE - INTEGRATION

OVERVIEW
--------
This module provides the "Bio-RAG" retrieval pipeline. It allows the Orchestra Agent to search for:
1. Static Genomic Traits (e.g., Sprinter Gene, Caffeine Metabolism)
2. Dynamic Epigenetic Insights (e.g., Biological Age, Smoking Signature)

FOLDER STRUCTURE 
---------------------------
- /chroma_db_final/          <-- The Pre-indexed Vector Database FOLDER
- rag_retriever.py           <-- The Python Module
- dummy_user_final_profile.json  <-- The Source Data (Reference)
- requirements.txt           <-- Dependencies

INSTALLATION
------------
pip install -r requirements.txt

HOW TO USE (PYTHON INTEGRATION)
-------------------------------
1. Import the class:
   from rag_retriever import BioRAG

2. Initialize (this connects to the local ./chroma_db_final folder):
   rag = BioRAG()

3. Retrieve Context (Input = User Query String):
   context_results = rag.search("What is my biological age?")

EXPECTED OUTPUT FORMAT
----------------------
The .search() method returns a List of Dictionaries. This is the exact format to inject into the SLM prompt:

[
  {
    "context": "Epigenetics (Aging): Chronological Age is 32, but Biological Age is 50.28...",
    "source": "Epigenetics",
    "type": "Dynamic",
    "topic": "Aging"
  },
  {
    "context": "Genetics: Metabolism - Slow Metabolizer. Caffeine stays in system longer...",
    "source": "Genomics",
    "type": "Static",
    "topic": "N/A"
  }
]

NOTES:
---------------
- The `vector_db_builder.py` is included for reproducibility but DOES NOT need to be run. The database is already pre-built in the `chroma_db_final` folder.
