from app.services.document_service import load_pdf

documents = load_pdf(
    "documents/Refatorando com padrões de projeto_ Um guia em Java.pdf"
)

for index, document in enumerate(documents):
    text = document.page_content.strip()

    print(f"\nPágina física: {index + 1}")
    print(f"Caracteres extraídos: {len(text)}")
    print(f"Conteúdo: {text[:250]}")

    if index == 9:
        break