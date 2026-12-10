from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="bge-m3"
)


def generate_embeddings(texts: list[str]):
    return embeddings.embed_documents(texts) # transforma os textos dos nossos chunks em vetores.


def generate_query_embedding(question: str):
    return embeddings.embed_query(question) # transforma a pergunta do usuário em um vetor.