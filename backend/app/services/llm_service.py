from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama( # ChatOllama: representa nosso modelo de linguagem.
    model="qwen2.5:1.5b", # model: indica qual modelo instalado no Ollama queremos utilizar.
    temperature=0 # temperature: controla a aleatoriedade das respostas. Usaremos 0 para favorecer respostas mais consistentes.
)

# ChatPromptTemplate: define a estrutura das mensagens.
# system: contém as regras e o comportamento esperado.
# human: representa a pergunta do usuário.
prompt_template = ChatPromptTemplate.from_messages([
    (
        "system",
        """
            Você é um sistema de consulta a documentos.

            REGRA OBRIGATÓRIA:
            Você só pode utilizar informações explicitamente
            presentes no CONTEXTO.

            É proibido utilizar conhecimentos externos,
            mesmo que sejam informações conhecidas ou corretas.

            Se a resposta não estiver explicitamente presente
            no contexto, responda exatamente:

            "Não encontrei informações suficientes nos documentos
            fornecidos para responder a essa pergunta."

            Não tente completar, deduzir ou complementar
            informações ausentes.

            CONTEXTO:
            {context}
            """
    ),
    (
        "human",
        "{question}"
    )
])

def generate_response(question: str, context: str) -> str:
    # qformat_messages(): substitui as variáveis e monta as mensagens.
    messages = prompt_template.format_messages(
        context=context,
        question=question
    )

    response = llm.invoke(messages) # envia uma mensagem ao modelo e aguarda a resposta.

    return response.content