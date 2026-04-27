[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/ZOWtHQgr)
# Atividade Avaliativa 04 — Desenvolvimento de Agente

## Objetivo da atividade

Nesta atividade, cada equipe deverá desenvolver uma aplicação web simples com comportamento de **agente**, utilizando **LangGraph** para orquestração do fluxo principal, **RAG** para recuperação de contexto em uma base de conhecimento e **LLM** para geração da resposta final.

A proposta é ir além de um chatbot que apenas recebe uma pergunta e devolve uma resposta. Espera-se que o sistema seja capaz de **interpretar o tipo de solicitação do usuário**, **decidir um caminho de execução**, **consultar a base de conhecimento** e **produzir uma saída adequada ao contexto**.

---

## Estrutura geral esperada

Cada solução deverá conter, obrigatoriamente:

- uma **interface web simples**;
- um **back-end em Python**;
- uso de **LangGraph** na orquestração do fluxo principal;
- uso de uma **base de conhecimento de domínio específico**;
- uso de **RAG** para recuperação de contexto;
- uso de uma **LLM** para geração da resposta final.

---

## O que caracteriza o “agente” nesta atividade

Para esta atividade, o sistema não deve ser apenas um fluxo fixo do tipo:

`pergunta -> busca -> resposta`

Espera-se que o projeto tenha pelo menos um comportamento de **decisão/orquestração**, por exemplo:

- classificar a intenção da pergunta;
- escolher um caminho de execução diferente conforme o tipo de solicitação;
- decidir entre responder, resumir, recomendar, montar checklist, plano ou roteiro;
- verificar se o contexto recuperado é suficiente antes de responder;
- adaptar a forma de saída conforme a solicitação do usuário.

Em outras palavras, o agente deverá **organizar o fluxo da aplicação**, e não apenas chamar uma LLM diretamente.

---

## Padronização mínima obrigatória do fluxo

Todas as equipes deverão implementar, no mínimo, um fluxo com as seguintes etapas conceituais:

1. **Receber a solicitação do usuário**  
2. **Classificar ou interpretar a solicitação**  
3. **Recuperar contexto na base de conhecimento**  
4. **Tomar uma decisão no fluxo**  
5. **Montar o prompt final**  
6. **Gerar a resposta com a LLM**  
7. **Retornar a resposta ao usuário**

### Observação importante
A etapa de decisão no fluxo é obrigatória. Ela é um dos principais elementos que diferenciam esta atividade de um chatbot simples com RAG.

---

## Requisitos mínimos do agente

Cada equipe deverá implementar, obrigatoriamente, os seguintes componentes lógicos no fluxo:

### 1. Nó de entrada
Responsável por receber a pergunta ou solicitação do usuário e preparar os dados iniciais do estado.

### 2. Nó de classificação, interpretação ou roteamento
Responsável por identificar o tipo de solicitação recebida, por exemplo:
- dúvida conceitual;
- pedido de resumo;
- pedido de recomendação;
- solicitação de checklist;
- dúvida sobre regra, prazo, processo ou documentação.

### 3. Nó de recuperação de contexto
Responsável por consultar a base de conhecimento e obter os trechos mais relevantes.

### 4. Nó de decisão
Responsável por escolher o caminho ou o tipo de resposta com base no pedido do usuário e/ou no contexto recuperado.

### 5. Nó de geração final
Responsável por montar o prompt e chamar a LLM para produzir a resposta.

---

## Interface

A interface não precisa ser sofisticada, mas deve funcionar de forma correta e integrada ao back-end.

Espera-se pelo menos:

- campo para digitação da solicitação;
- botão de envio;
- exibição da resposta do sistema;
- comunicação com o back-end;
- apresentação minimamente legível do resultado.

---

## Base de conhecimento

Cada equipe deverá escolher um domínio específico e montar uma base de conhecimento coerente com o tema escolhido.

A base pode ser formada por:

- arquivos PDF;
- arquivos TXT;
- páginas web;
- textos obtidos por scraping;
- documentação técnica;
- FAQs;
- manuais;
- regulamentos;
- conteúdos públicos relacionados ao domínio.

A base não deve ser extremamente pequena. Espera-se um volume minimamente representativo do domínio escolhido.

---

## Sugestões de comportamento do agente

A equipe poderá definir o comportamento do agente conforme o tema, desde que haja orquestração clara no fluxo. Alguns exemplos possíveis:

- identificar se a pergunta é conceitual ou operacional;
- decidir entre responder normalmente ou gerar um resumo;
- identificar se há informação suficiente na base;
- decidir entre gerar explicação, checklist, recomendação ou plano;
- adaptar o estilo da resposta ao tipo de solicitação.

---

## Exemplos breves para inspiração

### Exemplo 1 — Assistente acadêmico
O usuário pode perguntar sobre conteúdo, atividade, avaliação ou plano de estudo.  
O agente pode classificar a solicitação e escolher entre responder uma dúvida, gerar um resumo ou montar uma sugestão de estudo.

### Exemplo 2 — Tutor de programação
O usuário pode pedir explicação conceitual, exemplo de código ou ajuda para entender um erro.  
O agente pode identificar o tipo de ajuda e seguir um fluxo diferente para cada caso.

### Exemplo 3 — Atendimento ao cliente
O usuário pode perguntar sobre troca, pagamento, entrega ou produto.  
O agente pode classificar a solicitação e escolher entre responder com base em FAQ, política da empresa ou gerar um pequeno resumo de atendimento.

### Exemplo 4 — Assistente de documentação técnica
O usuário pode pedir explicação sobre instalação, comando, configuração ou erro.  
O agente pode identificar a categoria da dúvida e responder com base na documentação consultada.

### Exemplo 5 — Assistente de turismo
O usuário pode pedir recomendação de local, roteiro, alimentação ou pontos turísticos.  
O agente pode adaptar a resposta conforme a intenção identificada.

### Exemplo 6 — Orientação profissional
O usuário pode pedir explicação sobre uma profissão, comparação entre áreas ou sugestão de trilha de estudo.  
O agente pode escolher um formato de saída diferente para cada caso.

---

## Restrições

- Não é permitido utilizar API pronta de chatbot como solução da atividade.
- A aplicação não deve se limitar a consumir um chatbot já existente.
- O sistema deve ser construído com fluxo próprio.
- O uso de **LLM externa** é permitido apenas na etapa de geração da resposta final.
- O uso de **LangGraph** deve estar presente na organização do fluxo principal.

---

## O que será observado na avaliação

Serão considerados, entre outros, os seguintes aspectos:

- funcionamento geral da aplicação;
- uso adequado do LangGraph;
- existência de comportamento de agente no fluxo;
- integração entre recuperação de contexto e geração final;
- coerência entre domínio escolhido e base de conhecimento;
- clareza da arquitetura implementada;
- qualidade geral da resposta produzida;
- organização do código e documentação da solução.

---

## Entregáveis esperados

O repositório deverá conter:

- código-fonte completo;
- instruções de execução no `README.md`;
- descrição do tema escolhido;
- descrição breve da base de conhecimento utilizada;
- dependências do projeto;
- arquivos necessários para execução;
- explicação breve do fluxo do agente.

---

## Recomendação final

O foco desta atividade não está em construir uma interface complexa, mas sim em desenvolver uma aplicação com:

- domínio bem definido;
- fluxo organizado;
- uso de RAG;
- uso de LLM;
- uso de LangGraph;
- pelo menos um comportamento claro de decisão/orquestração que caracterize o sistema como um agente.

---
