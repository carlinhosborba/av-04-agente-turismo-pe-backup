from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from sentence_transformers import SentenceTransformer


DATA_DIR = Path("data/raw")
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


def load_txt_documents():
    documents = []

    for file_path in DATA_DIR.glob("*.txt"):
        content = file_path.read_text(encoding="utf-8").strip()

        if content:
            documents.append(
                Document(
                    page_content=content,
                    metadata={"source": file_path.name}
                )
            )

    return documents


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    return splitter.split_documents(documents)


def main():
    print("Carregando documentos...")
    documents = load_txt_documents()
    print(f"Documentos carregados: {len(documents)}")

    print("Quebrando documentos em chunks...")
    chunks = split_documents(documents)
    print(f"Total de chunks gerados: {len(chunks)}")

    print("Gerando embeddings...")
    embeddings = LocalSentenceTransformerEmbeddings(EMBEDDING_MODEL_NAME)

    print("Criando índice FAISS...")
    vectorstore = FAISS.from_documents(chunks, embeddings)

    Path(INDEX_DIR).mkdir(parents=True, exist_ok=True)
    vectorstore.save_local(INDEX_DIR)

    print("Ingestão concluída com sucesso.")
    print(f"Índice salvo em: {INDEX_DIR}")


if __name__ == "__main__":
    main()