from app.services.document_service import load_pdf
from app.services.chunk_service import split_documents

documents = load_pdf(
    "documents/Refatorando com padrões de projeto_ Um guia em Java.pdf"
)

chunks = split_documents(documents)

print(f"Total de páginas: {len(documents)}")
print(f"Total de chunks: {len(chunks)}")

short_chunks = [c for c in chunks if len(c.page_content.strip()) < 200]

print(f"Chunks com menos de 200 caracteres: {len(short_chunks)}")

print("\n--- Exemplos de chunks com conteúdo ---")

displayed = 0

for index, chunk in enumerate(chunks):
    if len(chunk.page_content.strip()) >= 300:
        print(f"\n--- Chunk {index} ---")
        print(f"Página física: {chunk.metadata['page'] + 1}")
        print(f"Tamanho: {len(chunk.page_content)} caracteres")
        print(chunk.page_content[:500])

        displayed += 1

    if displayed == 5:
        break