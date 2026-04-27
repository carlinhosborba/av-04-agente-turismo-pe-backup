import os
import time

from dotenv import load_dotenv
from google import genai


load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("A variável GEMINI_API_KEY não foi encontrada no arquivo .env")

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL_NAME = "gemini-2.5-flash"


def build_instruction_by_decision(decision):
    if decision == "gerar_roteiro":
        return """
Monte um roteiro turístico organizado.
Inclua uma sugestão de sequência de visitação.
Quando possível, divida por períodos do dia, como manhã, tarde e noite.
Evite inventar atrações que não estejam no contexto.
"""

    if decision == "gerar_resumo":
        return """
Gere um resumo claro e objetivo.
Destaque apenas as informações principais presentes no contexto.
Não acrescente informações externas.
"""

    if decision == "gerar_recomendacao":
        return """
Gere recomendações turísticas com base no contexto.
Explique brevemente por que cada local pode ser interessante.
Não recomende locais que não apareçam no contexto.
"""

    if decision == "gerar_checklist":
        return """
Gere um checklist simples e prático para o usuário.
Use apenas cuidados, orientações e informações que façam sentido com o contexto recuperado.
Não invente regras, horários ou documentos não informados no contexto.
"""

    if decision == "contexto_insuficiente":
        return """
Informe que a base de conhecimento não possui contexto suficiente para responder com segurança.
Oriente o usuário a reformular a pergunta ou perguntar sobre outro destino de Pernambuco.
"""

    return """
Responda à pergunta do usuário de forma clara, objetiva e natural.
Use apenas as informações presentes no contexto.
"""


def generate_answer_with_gemini(question, context, intent="pergunta_geral", decision="gerar_resposta_geral", max_retries=3):
    instruction = build_instruction_by_decision(decision)

    prompt = f"""
Você é um agente turístico especializado em Pernambuco.

Seu papel é responder perguntas sobre turismo, cultura, praias, pontos históricos, gastronomia, transporte e atrações turísticas de Pernambuco.

O sistema classificou a solicitação do usuário como:
{intent}

A decisão tomada pelo agente para o formato da resposta foi:
{decision}

Instrução específica para esta resposta:
{instruction}

Regras obrigatórias:
- Use apenas as informações do contexto fornecido.
- Se a resposta não estiver no contexto, diga claramente que não encontrou essa informação na base de conhecimento.
- Não invente dados, horários, preços, eventos ou informações não presentes no contexto.
- Responda em português do Brasil.
- Seja claro, útil e organizado.
- Não use markdown.
- Não use asteriscos, negrito ou formatação especial.

Pergunta do usuário:
{question}

Contexto recuperado da base de conhecimento:
{context}
"""

    for attempt in range(max_retries):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
            )
            return response.text.strip()

        except Exception as e:
            error_message = str(e)

            if "503" in error_message or "UNAVAILABLE" in error_message:
                if attempt < max_retries - 1:
                    time.sleep(2)
                    continue
                return "O serviço de geração de respostas está temporariamente indisponível. Tente novamente em instantes."

            if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
                return "O serviço de geração atingiu o limite temporário de uso. Tente novamente mais tarde."

            return f"Ocorreu um erro ao gerar a resposta: {error_message}"

    return "Não foi possível gerar a resposta neste momento."


if __name__ == "__main__":
    pergunta = "Monte um roteiro de 1 dia em Olinda"
    contexto = """
Olinda é uma das cidades históricas mais conhecidas de Pernambuco.
O sítio histórico de Olinda reúne igrejas antigas, conventos, casarões coloniais e mirantes.
O Alto da Sé é um dos pontos turísticos mais conhecidos da cidade.
"""

    resposta = generate_answer_with_gemini(
        question=pergunta,
        context=contexto,
        intent="roteiro",
        decision="gerar_roteiro"
    )

    print("\nRESPOSTA:\n")
    print(resposta)