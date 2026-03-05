# Local Document Question Answering using RAG

This project implements a **Retrieval-Augmented Generation (RAG)** system that allows users to ask questions about PDF documents.

## Features
- Document question answering using RAG
- FAISS vector database for semantic search
- HuggingFace embeddings
- Local LLM inference using Phi-3 via Ollama
- Streamlit web interface

## Tech Stack
- Python
- LangChain
- Ollama (Phi-3)
- FAISS
- HuggingFace Embeddings
- Streamlit

## How it Works

PDF → Text Chunking → Embeddings → FAISS Vector Search → Phi3 → Answer

## Run the Project

Install dependencies:
