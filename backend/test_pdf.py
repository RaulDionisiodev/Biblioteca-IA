from app.services.document_service import load_pdf

documents = load_pdf("documents/Refatorando com padrões de projeto_ Um guia em Java.pdf")

print(f"Total de páginas: {len(documents)}")

for document in documents[:2]:
    print("\n--- Página ---")
    print(document.metadata)
    print(document.page_content[:500])