class BaseRetriever:
    def __init__(self, store, source_type: str):
        self.store = store
        self.source_type = source_type

    def run(self, query: str):
        docs = self.store.similarity_search(query)
        for d in docs:
            d.metadata["source_type"] = self.source_type
        return docs
