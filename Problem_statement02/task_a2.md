# Problem Statement02 - Assignment 2

## Key  Architectural Components to Create a Chatbot Based on LLM - High Level Approach

A chatbot is not just LLM API call. It is a full system:

Architectural Flow:
User -> UI -> Guardrails -> Memory -> Retrival(RAG) -> LLM -> TOOLS -> Guardrails -> Response

Components:

1.) Frontend / Interface: Web chat, Whatsapp, or API. sends user query.
2.) Input Guardrails / Security Layer: Most important for companies . Block prompt injection, jailbreak, PII, abusive content. Check rate limit.
3.) Conversation Memory: Short-term memory (last 5-10 messages ) + Long-term memory (user profile, summary). Use Redis or DB
4.) Intent + Retrival (RAG): If question needs Knowledge , embed query that gives search Vector DB -> get relevant docs -> give to LLM as Context. This reduces hallucination.
5.) LLM Orchestration: Core brain. Use langchain / LangGraph, Handles prompt template, function calling, tool selection.
6.) Tools / Agents: Calculator, Web search, Database query, API calls, LLM decides which tool to use.
7.) Output Guardrails: Filter output, remove PII, check facuality, and add citations.
8.) Backend & Observability: FastAPI, logging, monitoring prompts, tokens, latency, cost, user feedback.

Finally My Approach is start simple LLM, Prompt, and then add memory, add RAG, add Tools, then add Guardrails & Evaluation, Never deploy without evaluation and security layer.


