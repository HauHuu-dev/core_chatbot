# app/data/scripts/ingest.py

import os
from typing import List

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

from app.services.vectorstores import VectorStoreService

# ================= CONFIG =================

DATA_DIR = "app/data"

COLLECTION_MAP = {
    "policy": "policy_chunks",
    "market": "market_chunks",
    "theory": "theory_chunks",
}

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

# ==========================================

splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
)


# ---------- LOAD DOCUMENTS (TXT / MD / PDF) ----------

def load_documents(folder_path: str) -> List[Document]:
    documents: List[Document] = []

    if not os.path.exists(folder_path):
        print(f"⚠️ Folder not found: {folder_path}")
        return documents

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # ---- TXT / MD ----
        if filename.endswith(".txt") or filename.endswith(".md"):
            print(f"📄 Load text file: {filename}")
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()

            chunks = splitter.split_text(text)
            for i, chunk in enumerate(chunks):
                documents.append(
                    Document(
                        page_content=chunk,
                        metadata={
                            "source": filename,
                            "type": "text",
                            "chunk_id": i,
                        },
                    )
                )

        # ---- PDF ----
        elif filename.endswith(".pdf"):
            print(f"📕 Load PDF file: {filename}")
            reader = PdfReader(file_path)

            full_text = ""
            for page_idx, page in enumerate(reader.pages):
                text = page.extract_text()
                if text:
                    full_text += text + "\n"

            if not full_text.strip():
                print(f"⚠️ PDF has no extractable text: {filename}")
                continue

            chunks = splitter.split_text(full_text)
            for i, chunk in enumerate(chunks):
                documents.append(
                    Document(
                        page_content=chunk,
                        metadata={
                            "source": filename,
                            "type": "pdf",
                            "chunk_id": i,
                        },
                    )
                )

    return documents


# ---------- INGEST PIPELINE ----------

def ingest():
    print("🚀 START INGEST")

    vector_service = VectorStoreService()

    for folder, collection_name in COLLECTION_MAP.items():
        folder_path = os.path.join(DATA_DIR, folder)

        print(f"\n📂 Processing folder: {folder_path}")
        docs = load_documents(folder_path)

        print(f"📥 Ingest {len(docs)} documents into `{collection_name}`")

        if not docs:
            print("⚠️ No documents found, skip.")
            continue

        vector_service.register(collection_name)
        vector_service.add_documents(collection_name, docs)

    print("\n✅ INGEST DONE")


# ---------- ENTRY ----------

if __name__ == "__main__":
    ingest()
