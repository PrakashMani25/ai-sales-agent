# main.py
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.vectorstores import VectorStoreRetriever
from langchain_community.document_loaders import TextLoader
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
print(api_key)

# Step 1: Load your text file
loader = TextLoader("businesses.txt")
documents = loader.load()

# Step 2: Create embeddings
embeddings = OpenAIEmbeddings(openai_api_key=api_key)

# Step 3: Create vector store (FAISS)
vectorstore = FAISS.from_documents(documents, embeddings)

# Step 4: Setup Retrieval QA chain
retriever = vectorstore.as_retriever()
qa_chain = RetrievalQA.from_chain_type(
    llm=ChatOpenAI(temperature=0, api_key=api_key),
    retriever=retriever
)

# Step 5: Ask questions
while True:
    query = input("\nAsk a question (or type 'exit'): ")
    if query.lower() == "exit":
        break
    answer = qa_chain.run(query)
    print("\nAnswer:", answer)
