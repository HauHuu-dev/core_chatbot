from qdrant_client import QdrantClient
from qdrant_client.http import models as qmodels
from langchain_qdrant import QdrantVectorStore
from langchain_qdrant.qdrant import RetrievalMode
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant.fastembed_sparse import FastEmbedSparse

class VectorStoreService:
    def __init__(self, path="qdrant_db"):
        self.client = QdrantClient(path=path)

        self.dense = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.sparse = FastEmbedSparse(model_name="Qdrant/bm25")

        self.dim = len(self.dense.embed_query("test"))
        self.stores = {}

    def register(self, name: str):
        if not self.client.collection_exists(name):
            self.client.create_collection(
                collection_name=name,
                vectors_config=qmodels.VectorParams(
                    size=self.dim,
                    distance=qmodels.Distance.COSINE,
                ),
                sparse_vectors_config={"sparse": qmodels.SparseVectorParams()},
            )

        self.stores[name] = QdrantVectorStore(
            client=self.client,
            collection_name=name,
            embedding=self.dense,
            sparse_embedding=self.sparse,
            retrieval_mode=RetrievalMode.HYBRID,
            sparse_vector_name="sparse",
        )

    def search(self, name: str, query: str, k: int = 10):
        return self.stores[name].similarity_search(query, k=k)
    
    def add_documents(self, collection_name, docs):
        if collection_name not in self.stores:
            raise ValueError(f"Collection {collection_name} not registered")

        store = self.stores[collection_name]
        store.add_documents(docs)

