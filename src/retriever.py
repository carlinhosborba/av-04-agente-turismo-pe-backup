from langchain_community.vectorstores import FAISS
from sentence_transformers import SentenceTransformer


INDEX_DIR = "data/faiss_index"
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class LocalSentenceTransformerEmbeddings:
    def __init__(self, model_name: str):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts):
        return self.model.encode(texts, convert_to_numpy=True).tolist()

    def embed_query(self, text):
        return self.model.encode(text, convert_to_numpy=True).tolist()

    def __call__(self, text):
        return self.embed_query(text)


def get_vectorstore():
    embeddings = LocalSentenceTransformerEmbeddings(EMBEDDING_MODEL_NAME)

    vectorstore = FAISS.load_local(
        INDEX_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore


def search_documents(query, k=3):
    vectorstore = get_vectorstore()
    results = vectorstore.similarity_search(query, k=k)
    return results


if __name__ == "__main__":
    pergunta = "Quais lugares históricos posso visitar em Olinda?"
    resultados = search_documents(pergunta, k=3)

    print(f"\nPergunta: {pergunta}\n")

    for i, doc in enumerate(resultados, start=1):
        print(f"Resultado {i}:")
        print(f"Fonte: {doc.metadata.get('source', 'desconhecida')}")
        print(doc.page_content)
        print("\n" + "-" * 80 + "\n")