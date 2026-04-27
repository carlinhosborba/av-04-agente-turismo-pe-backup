# Atividade Avaliativa 04 — Desenvolvimento de Agente

## Agente de Turismo em Pernambuco

Este projeto consiste em uma aplicação web simples com comportamento de agente, desenvolvida em Python com Flask, LangGraph, RAG e LLM.

O sistema funciona como um agente turístico especializado em Pernambuco. Ele recebe uma solicitação do usuário, interpreta o tipo de pedido, recupera informações em uma base de conhecimento sobre turismo em Pernambuco e gera uma resposta adequada ao contexto.

A proposta vai além de um chatbot simples, pois o fluxo não segue apenas o modelo pergunta → busca → resposta. O agente classifica a intenção da pergunta, toma uma decisão no fluxo e adapta o formato da resposta final.

---

## Tema escolhido

O domínio escolhido foi turismo em Pernambuco.

A aplicação pode responder dúvidas sobre destinos, praias, pontos turísticos, cultura, gastronomia, transporte e atrações de Pernambuco. Também pode gerar roteiros, recomendações, resumos e checklists conforme o tipo de solicitação feita pelo usuário.

Exemplos de perguntas:

- Monte um roteiro de 1 dia em Recife Antigo
- Resuma os principais pontos turísticos de Olinda
- Me recomende praias em Pernambuco
- Faça um checklist para visitar Porto de Galinhas
- O que posso visitar em Fernando de Noronha?

---

## Base de conhecimento

A base de conhecimento está localizada na pasta `data/raw`.

Ela é composta por arquivos de texto sobre destinos e temas turísticos de Pernambuco, incluindo:

- Recife
- Recife Antigo
- Marco Zero
- Olinda
- Alto da Sé
- Porto de Galinhas
- Praia de Boa Viagem
- Praia dos Carneiros
- Ilha de Itamaracá
- Fernando de Noronha
- Tamandaré
- Maracaípe
- Muro Alto
- Gastronomia pernambucana
- Frevo
- Carnaval de Olinda
- Transporte em Pernambuco
- Instituto Ricardo Brennand
- Cais do Sertão

Esses textos são processados e indexados em uma base vetorial FAISS, armazenada em `data/faiss_index`.

---

## Tecnologias utilizadas

- Python
- Flask
- LangGraph
- LangChain
- FAISS
- Sentence Transformers
- Gemini API
- HTML
- CSS
- JavaScript

---

## Arquitetura geral

A aplicação possui uma interface web simples, um back-end em Python e um fluxo de agente implementado com LangGraph.

Estrutura principal:

```text
app.py
src/
  graph.py
  retriever.py
  llm.py
  ingest.py
data/
  raw/
  faiss_index/
templates/
  index.html
static/
  style.css
  script.js
```

---

## Fluxo do agente

O fluxo principal do agente está implementado no arquivo `src/graph.py`.

O fluxo possui as seguintes etapas:

1. Receber a solicitação do usuário;
2. Preparar o estado inicial;
3. Classificar a intenção da solicitação;
4. Recuperar contexto na base de conhecimento usando RAG;
5. Montar o contexto recuperado;
6. Tomar uma decisão sobre o tipo de resposta;
7. Montar o prompt final;
8. Chamar a LLM para gerar a resposta;
9. Retornar a resposta para a interface web.

---

## Nós do LangGraph

O projeto utiliza LangGraph para organizar o fluxo principal da aplicação.

Os principais nós são:

### `input_node`

Recebe a pergunta do usuário e prepara os dados iniciais do estado.

### `classify_intent`

Classifica a solicitação do usuário em categorias como:

- roteiro
- resumo
- recomendação
- checklist
- pergunta geral

### `retrieve_context`

Consulta a base vetorial FAISS e recupera os trechos mais relevantes da base de conhecimento.

### `build_context`

Organiza os trechos recuperados em um único contexto textual.

### `decision_node`

Toma uma decisão com base na intenção identificada e no contexto recuperado.

As possíveis decisões são:

- gerar roteiro
- gerar resumo
- gerar recomendação
- gerar checklist
- gerar resposta geral
- informar contexto insuficiente

### `generate_final_answer`

Monta o prompt final de acordo com a decisão tomada e chama a LLM para gerar a resposta.

---

## Comportamento de agente

O sistema apresenta comportamento de agente porque interpreta a solicitação do usuário e adapta o caminho da execução.

Por exemplo:

- Se o usuário pede “Monte um roteiro de 1 dia em Recife Antigo”, o agente classifica como `roteiro` e decide gerar uma resposta em formato de roteiro.
- Se o usuário pede “Resuma os principais pontos turísticos de Olinda”, o agente classifica como `resumo` e decide gerar uma resposta resumida.
- Se o usuário pede “Me recomende praias em Pernambuco”, o agente classifica como `recomendacao` e decide gerar recomendações.
- Se o usuário pede “Faça um checklist para visitar Porto de Galinhas”, o agente classifica como `checklist` e decide montar uma lista prática.

Dessa forma, a aplicação não apenas busca informações, mas também organiza o fluxo de resposta de acordo com a intenção do usuário.

---

## RAG

O projeto utiliza RAG para recuperar contexto da base de conhecimento antes da geração da resposta.

O processo ocorre da seguinte forma:

1. A pergunta do usuário é transformada em embedding;
2. A base vetorial FAISS busca os textos mais semelhantes;
3. Os trechos recuperados são enviados como contexto para a LLM;
4. A LLM gera a resposta final usando apenas o contexto fornecido.

---

## LLM

A geração da resposta final é feita com uma LLM por meio da API Gemini.

A LLM é usada somente na etapa final de geração da resposta. Antes disso, o fluxo é organizado pelo próprio sistema com LangGraph, classificação de intenção, recuperação de contexto e decisão.

---

## Como executar o projeto

### 1. Criar ambiente virtual

```bash
python3 -m venv .venv
```

### 2. Ativar ambiente virtual

```bash
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Criar arquivo `.env`

Na raiz do projeto, crie um arquivo chamado `.env` e adicione a chave da API Gemini:

```env
GEMINI_API_KEY=sua_chave_aqui
```

### 5. Executar teste do grafo

```bash
python3 src/graph.py
```

### 6. Executar aplicação web

```bash
python3 app.py
```

Depois, acesse no navegador:

```text
http://127.0.0.1:5000
```

---

## Exemplos de uso

Perguntas que podem ser testadas na aplicação:

```text
Monte um roteiro de 1 dia em Recife Antigo
```

```text
Resuma os principais pontos turísticos de Olinda
```

```text
Me recomende praias em Pernambuco
```

```text
Faça um checklist para visitar Porto de Galinhas
```

```text
O que posso visitar em Fernando de Noronha?
```

---

## Observação sobre a chave da API

O arquivo `.env` não deve ser enviado para o GitHub, pois contém a chave da API. Por isso, cada pessoa que executar o projeto deve criar seu próprio arquivo `.env` localmente.

---

## Autor

Carlos Borba de Barros Silva
