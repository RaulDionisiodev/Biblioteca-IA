from fastapi import FastAPI

app = FastAPI(
    title="Biblioteca IA",
    description="Assistente de pesquisa baseado em bibliografia",
    version="0.1.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "application": "Biblioteca IA"
    }