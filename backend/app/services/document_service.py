from pathlib import Path
from langchain_community.document_loaders import PyMuPDFLoader


def load_pdf(file_path: str):
    path = Path(file_path).resolve()

    if not path.is_file():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {path}"
        )

    loader = PyMuPDFLoader(str(path))

    return loader.load()