from app.services.llm_service import generate_response

context = """
O princípio da responsabilidade única estabelece
que um módulo deve ter uma, e apenas uma, razão
para mudar.
"""

question = "O que é o princípio da responsabilidade única?"

answer = generate_response(question, context)

print(answer)