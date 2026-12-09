import httpx

OLLAMA_URL = "http://localhost:11434"


async def generate_response(question: str):
    # payload: representa os dados que enviaremos ao modelo.
    payload = {
        "model": "qwen2.5:1.5b",
        "messages": [
            {
                "role": "system", # system: define o comportamento esperado do assistente.
                "content": (
                    "Você é um assistente de pesquisa acadêmica. "
                    "Responda de maneira clara e objetiva."
                )
            },
            {
                "role": "user", # user: contém a pergunta.
                "content": question
            }
        ],
        "stream": False # stream: False: solicita que o Ollama aguarde a geração completa antes de responder.
    }

    async with httpx.AsyncClient(timeout=120.0) as client:

        response = await client.post(
            f"{OLLAMA_URL}/api/chat",
            json=payload
        )

        response.raise_for_status()

        result = response.json() # response.json(): transforma a resposta HTTP em um objeto Python

        return {
            "answer": result["message"]["content"],
            "model": result["model"],
            "prompt_tokens": result.get("prompt_eval_count"),
            "completion_tokens": result.get("eval_count"),
            "total_duration": result.get("total_duration")
        }