import chromadb 
from chromadb.utils import embedding_functions 
 
class VectorStore: 
    def __init__(self): 
        self.client = chromadb.Client() 
        self.collection = self.client.get_or_create_collection( 
            name="code_embeddings", 
            embedding_function=embedding_functions.SentenceTransformerEmbeddingFunction( 
                model_name="all-MiniLM-L6-v2" 
            ) 
        ) 
 
    def add_texts(self, texts): 
        if not texts: 
            return 
        ids = [f"doc_{i}" for i in range(len(texts))] 
        self.collection.add( 
            documents=texts, 
            ids=ids 
        ) 
 
    def search(self, query, k=3): 
        results = self.collection.query( 
            query_texts=[query], 
            n_results=k 
        ) 
        return results['documents'][0] if results['documents'] else [] 
