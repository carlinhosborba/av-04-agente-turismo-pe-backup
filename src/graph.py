from typing import TypedDict, List

from langgraph.graph import StateGraph, START, END

from retriever import search_documents
from llm import generate_answer_with_gemini


class ChatState(TypedDict):
    question: str
    intent: str
    retrieved_docs: List[str]
    context: str
    decision: str
    answer: str


def input_node(state: ChatState):
    """
    Nó de entrada:
    recebe a pergunta do usuário e prepara o estado inicial.
    """
    question = state["question"].strip()

    return {
        "question": question
    }


def classify_intent(state: ChatState):
    """
    Nó de classificação:
    interpreta a solicitação do usuário e identifica o tipo de resposta esperada.
    """
    question = state["question"].lower()

    if any(word in question for word in ["roteiro", "itinerário", "programação", "dia em", "fim de semana"]):
        intent = "roteiro"
    elif any(word in question for word in ["resuma", "resumo", "resumir", "principais pontos"]):
        intent = "resumo"
    elif any(word in question for word in ["recomende", "recomendação", "indique", "sugira", "melhor lugar"]):
        intent = "recomendacao"
    elif any(word in question for word in ["checklist", "lista", "levar", "preparar", "documentos", "cuidados"]):
        intent = "checklist"
    else:
        intent = "pergunta_geral"

    return {
        "intent": intent
    }


def retrieve_context(state: ChatState):
    """
    Nó de recuperação:
    consulta a base vetorial FAISS e recupera os trechos mais relevantes.
    """
    results = search_documents(state["question"], k=4)
    docs_text = [doc.page_content for doc in results]

    return {
        "retrieved_docs": docs_text
    }


def build_context(state: ChatState):
    """
    Nó de montagem do contexto:
    junta os trechos recuperados para serem usados no prompt final.
    """
    context = "\n\n".join(state["retrieved_docs"])

    return {
        "context": context
    }


def decision_node(state: ChatState):
    """
    Nó de decisão:
    escolhe o tipo de saída com base na intenção classificada
    e na existência de contexto recuperado.
    """
    intent = state["intent"]
    context = state["context"].strip()

    if not context:
        decision = "contexto_insuficiente"
    elif intent == "roteiro":
        decision = "gerar_roteiro"
    elif intent == "resumo":
        decision = "gerar_resumo"
    elif intent == "recomendacao":
        decision = "gerar_recomendacao"
    elif intent == "checklist":
        decision = "gerar_checklist"
    else:
        decision = "gerar_resposta_geral"

    return {
        "decision": decision
    }


def generate_final_answer(state: ChatState):
    """
    Nó de geração final:
    monta o prompt final conforme a decisão tomada e chama a LLM.
    """
    question = state["question"]
    context = state["context"]
    intent = state["intent"]
    decision = state["decision"]

    answer = generate_answer_with_gemini(
        question=question,
        context=context,
        intent=intent,
        decision=decision
    )

    return {
        "answer": answer
    }


graph_builder = StateGraph(ChatState)

graph_builder.add_node("input_node", input_node)
graph_builder.add_node("classify_intent", classify_intent)
graph_builder.add_node("retrieve_context", retrieve_context)
graph_builder.add_node("build_context", build_context)
graph_builder.add_node("decision_node", decision_node)
graph_builder.add_node("generate_final_answer", generate_final_answer)

graph_builder.add_edge(START, "input_node")
graph_builder.add_edge("input_node", "classify_intent")
graph_builder.add_edge("classify_intent", "retrieve_context")
graph_builder.add_edge("retrieve_context", "build_context")
graph_builder.add_edge("build_context", "decision_node")
graph_builder.add_edge("decision_node", "generate_final_answer")
graph_builder.add_edge("generate_final_answer", END)

chat_graph = graph_builder.compile()


if __name__ == "__main__":
    result = chat_graph.invoke({
        "question": "Monte um roteiro de 1 dia em Recife Antigo",
        "intent": "",
        "retrieved_docs": [],
        "context": "",
        "decision": "",
        "answer": ""
    })

    print("\nINTENÇÃO IDENTIFICADA:")
    print(result["intent"])

    print("\nDECISÃO DO AGENTE:")
    print(result["decision"])

    print("\nRESPOSTA FINAL:\n")
    print(result["answer"])