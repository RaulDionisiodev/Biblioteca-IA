from app.services.document_service import load_pdf
from app.services.chunk_service import split_documents
from app.services.embedding_service import (
    generate_embeddings,
    generate_query_embedding
)

documents = load_pdf(
    "documents/Refatorando com padrões de projeto_ Um guia em Java.pdf"
)

chunks = split_documents(documents)

# Vamos utilizar três chunks para o primeiro teste.
texts = [
    chunk.page_content
    for chunk in chunks[7:10]
]

vectors = generate_embeddings(texts)

question = "Como funcionam os padrões de projeto?"

query_vector = generate_query_embedding(question)

print(f"Quantidade de chunks: {len(vectors)}")
print(f"Dimensões do vetor: {len(vectors[0])}")
print(f"Dimensões da pergunta: {len(query_vector)}")

print("\nPrimeiros valores do vetor:")
print(vectors[0][:10])