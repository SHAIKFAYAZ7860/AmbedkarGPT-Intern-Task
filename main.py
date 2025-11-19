from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA


def build_vector_db():
    print("Loading speech.txt...")
    loader = TextLoader("speech.txt")
    documents = loader.load()

    print("Splitting text...")
    splitter = CharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    chunks = splitter.split_documents(documents)

    print("Creating embeddings...")
    embed = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    print("Creating Chroma vector store...")
    vectordb = Chroma.from_documents(chunks, embed, persist_directory="db")
    vectordb.persist()

    print("Vector DB created successfully!")
    return vectordb


def run_qa():
    print("Loading database...")
    embed = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectordb = Chroma(persist_directory="db", embedding_function=embed)

    print("Starting QA system...")
    llm = Ollama(model="mistral")

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectordb.as_retriever()
    )

    print("\nAsk any question about the speech. Type 'exit' to quit.\n")
    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break

        # Updated method — no warnings
        result = qa.invoke({"query": query})
        print("Answer:", result["result"])
        print()


if __name__ == "__main__":
    build_vector_db()
    run_qa()
