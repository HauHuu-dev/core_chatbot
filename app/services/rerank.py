# from flashrank import Ranker, RerankRequest
# from langchain_core.documents import Document

# class RerankService:
#     def __init__(self, top_k=5):
#         self.ranker = Ranker("ms-marco-MiniLM-L-12-v2")
#         self.top_k = top_k

#     def rerank(self, question, docs):
#         passages = [
#             {"id": str(i), "text": d.page_content, "meta": d.metadata}
#             for i, d in enumerate(docs)
#         ]

#         results = self.ranker.rerank(
#             RerankRequest(query=question, passages=passages)
#         )[: self.top_k]

#         return [
#             Document(page_content=r["text"], metadata=r["meta"])
#             for r in results
#         ]
class RerankService:
    def __init__(self):
        pass

    def rerank(self, question, docs):
        # fallback: không rerank, trả nguyên docs
        return docs[:5]
