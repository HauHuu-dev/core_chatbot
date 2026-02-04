# # from services.llm import LLMService
# # from services.vectorstores import VectorStoreService
# # from services.rerank import RerankService
# # from graph.build_graph import build_graph
# # from graph.state import AgentState

# # # from transformers import BitsAndBytesConfig
# # # from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

# # # quant = BitsAndBytesConfig(load_in_4bit=True)

# # # hf = HuggingFacePipeline.from_model_id(
# # #     model_id="Qwen/Qwen3-4B-Instruct-2507",
# # #     task="text-generation",
# # #     model_kwargs={"quantization_config": quant, "device_map": "auto"},
# # #     pipeline_kwargs={"max_new_tokens": 512, "do_sample": False},
# # # )

# # # llm = LLMService(ChatHuggingFace(llm=hf))

# # from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
# # import os

# # MODEL_ID = "Qwen/Qwen2.5-1.5B-Instruct"

# # llm_pipeline = HuggingFacePipeline.from_model_id(
# #     model_id=MODEL_ID,
# #     task="text-generation",
# #     model_kwargs={
# #         "device_map": "auto",
# #     },
# #     pipeline_kwargs={
# #         "max_new_tokens": 512,
# #         "do_sample": False,
# #         "return_full_text": False,
# #     },
# # )

# # chat_model = ChatHuggingFace(
# #     llm=llm_pipeline,
# #     model_id=MODEL_ID,   # 🔥 BẮT BUỘC
# # )



# # vector = VectorStoreService()
# # vector.register("policy_chunks")
# # vector.register("market_chunks")
# # vector.register("theory_chunks")

# # reranker = RerankService()

# # graph = build_graph(llm, vector, reranker)

# # res = graph.invoke(AgentState(question="Mở công ty cần điều kiện gì?"))
# # print(res.final_answer)

# # app/main.py

# from graph.build_graph import build_graph
# from graph.state import AgentState
# from services.llm import LLMService
# from services.vectorstores import VectorStoreService
# from services.rerank import RerankService

# from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace

# MODEL_ID = "Qwen/Qwen2.5-1.5B-Instruct"


# def bootstrap():
#     # ---- LLM ----
#     llm_pipeline = HuggingFacePipeline.from_model_id(
#         model_id=MODEL_ID,
#         task="text-generation",
#         model_kwargs={"device_map": "auto"},
#         pipeline_kwargs={
#             "max_new_tokens": 64,
#             "do_sample": False,
#             "return_full_text": False,
#         },
#     )

#     chat_model = ChatHuggingFace(
#         llm=llm_pipeline,
#         model_id=MODEL_ID,
#     )

#     llm = LLMService(chat_model)

#     # ---- VectorStore ----
#     vector = VectorStoreService()
#     vector.register("policy_chunks")
#     vector.register("market_chunks")
#     vector.register("theory_chunks")

#     # ---- Reranker (đã tắt download) ----
#     reranker = RerankService()

#     # ---- Graph ----
#     return build_graph(llm, vector, reranker)


# if __name__ == "__main__":
#     graph = bootstrap()
#     result = graph.invoke(
#         AgentState(question="Mở công ty cần điều kiện gì?")
#     )
#     print("\n===== ANSWER =====")
#     print(result)
#     print("==================\n")


# app/main.py
from typing import List
from fastapi import FastAPI
from pydantic import BaseModel

from app.graph.build_graph import build_graph
from app.graph.state import AgentState
from app.services.llm import LLMService
from app.services.vectorstores import VectorStoreService
from app.services.rerank import RerankService

from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace

MODEL_ID = "Qwen/Qwen2.5-1.5B-Instruct"

# -------- FastAPI --------
app = FastAPI(title="Core Chatbot API")


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str
    policy_query: str
    theory_query: str
    market_query: str
    context: List[str]



# -------- BOOTSTRAP (LOAD 1 LẦN) --------
def bootstrap():
    print("🚀 Booting services...")

    llm_pipeline = HuggingFacePipeline.from_model_id(
        model_id=MODEL_ID,
        task="text-generation",
        model_kwargs={"device_map": "auto"},
        pipeline_kwargs={
            "max_new_tokens": 64,   # 🔥 nhỏ cho Mac
            "do_sample": False,
            "return_full_text": False,
        },
    )

    chat_model = ChatHuggingFace(
        llm=llm_pipeline,
        model_id=MODEL_ID,
    )
    llm = LLMService(chat_model)

    vector = VectorStoreService()
    vector.register("policy_chunks")
    vector.register("market_chunks")
    vector.register("theory_chunks")

    reranker = RerankService()  # đang ở no-rerank mode

    graph = build_graph(llm, vector, reranker)

    print("✅ System ready")
    return graph


GRAPH = bootstrap()


# -------- API --------
@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    result = GRAPH.invoke(
        AgentState(question=req.question)
    )
    return {
        
        "policy_query": result["policy_query"],
        "theory_query": result["theory_query"],
        "market_query": result["market_query"],
        "context": [doc.page_content for doc in result["final_context"]],
        "answer": result["final_answer"],

    }
