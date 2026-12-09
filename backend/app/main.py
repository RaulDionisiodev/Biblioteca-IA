from fastapi import FastAPI, HTTPException


from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.ollama_service import generate_response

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

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        result = await generate_response(request.question)
        return result

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao consultar o modelo: {str(error)}"
        )