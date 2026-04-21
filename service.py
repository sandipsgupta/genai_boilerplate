import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Load environment variables from the .env file
load_dotenv()

class GenAIService:
    def __init__(self, config):
        """
        Initializes the GenAI model and Vector Store connections.
        Pulls standard parameters from the provided config dictionary.
        """
        self.api_key = os.getenv("LLM_API_KEY")
        self.model_name = config.get("model_name", "default-model")
        self.temperature = config.get("temperature", 0.7)
        # Pulls max_tokens from config.json so it is ready for the LLM
        self.max_tokens = config.get("max_tokens", 1024) 
        
        # Initialize our embedding model (HuggingFace is free and runs locally)
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vector_store = None

    def ingest_text(self, text: str):
        """Chunks the text, embeds it, and stores it in FAISS."""
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = text_splitter.split_text(text)
        
        # Create or update the vector store
        if self.vector_store is None:
            self.vector_store = FAISS.from_texts(chunks, self.embeddings)
        else:
            self.vector_store.add_texts(chunks)
            
        return f"Successfully ingested {len(chunks)} chunks of text."

    def generate_response(self, prompt: str, use_rag: bool = False) -> str:
        """Generates a response, optionally using retrieved context."""
        context = ""
        
        # Safety check: Prevents the app from crashing if the API key is missing
        if not self.api_key or self.api_key == "your_actual_api_key_goes_here":
            return "Error: Please add a valid LLM_API_KEY to your .env file."
        
        # If RAG is enabled and we have ingested documents, retrieve relevant chunks
        if use_rag and self.vector_store is not None:
            docs = self.vector_store.similarity_search(prompt, k=3)
            context = "\n".join([doc.page_content for doc in docs])
            context = f"\n\nContext found:\n{context}"
            
        # Placeholder for real SDK logic (OpenAI/Gemini)
        # We output all the config variables here to prove the file is reading properly
        return f"[Mock {self.model_name} | Temp: {self.temperature} | Max Tokens: {self.max_tokens}]: I received your prompt: '{prompt}'. {context}"
