
              Assignment
              
Name: Amudhan S
GitHub:https://github.com/amudhan105/data-integration-assignment

---

## Problem Statement 01 - Data Integration

### Q1: API Data Retrieval and Storage
File: [task_1_api_to_sqlite.py](Problem_statement01/task_1_api_to_sqlite.py)
**Approach:** Fetch books from OpenLibrary API -> Parse JSON (title, author, year) -> Store in SQLite `books.db` -> Display.
Output:
task_1_api_to_sqlite.py

(1, 'Learning Python', 'Mark Lutz, David Ascher', 1999)
(2, 'Python For Data Analysis', 'Wes McKinney', 2012)
(3, 'Fluent Python', 'Luciano Ramalho', 2015)
(4, 'Black Hat Python', 'Justin Seitz, Tim Arnold', 2014)
(5, 'Python Cookbook', 'Alex Martelli, David Ascher, David M. Beazley, Brian K. Jones', 2002)
(6, 'Core Python Programming', 'R. Nageswara Rao', 2016)
(7, 'Python', 'Mark Lutz', 1998)
(8, 'Automate the Boring Stuff with Python', 'Al Sweigart', 2015)
(9, 'Programming Python', 'Mark Lutz', 1996)
(10, 'Think Python', 'Allen B. Downey, Allen Downey', 2009)


### Q2: Data Processing and Visualization
File: [task_2_student_test_score.py](Problem_statement01/task_2_student_test_score.py)
Approach:Read student name and test scores -> Calculate average -> Create bar chart with average line.
Output: Average Score: 87.00
Chart:scores_chart.png

### Q3: CSV Data Import to Database
File: [task_3_csv_to_database.py](Problem_statement01/task_3_csv_to_database.py)
Approach: Read users.csv using csv module -> Insert into SQLite with parameterized queries -> Verify by SELECT.

output:

[(1, 'Amudhan', 'amudhan2003@gamil.com'), (2, 'Keerthana Rampa', 'keerthana1245@gmail.com'), (3, 'Atharva Shah', 'atharva1786@gmail.com'), (4, 'Guarav Kumar Mishra', 'guaravk1230@gmail.com'), (5, 'Mehlam Shakir', 'mehlams4567@gmail.com')]


### Q4: Most Complex Python Code
Project: SOC Helper API - FastAPI Backend for SOC Analysts
Link:https://github.com/amudhan105/soc-helper/blob/master/backend/main.py
Why Complex:5 APIs in one backend - Alert Triage, Log Analyzer, IP Lookup, Hash Generator, Quick Reference. Uses FastAPI, Pydantic for validation, regex to extract IPs from logs, and requests for threat intel. Hardest part was severity logic - e.g. "ransomware" = CRITICAL, "port scan" = MEDIUM and the alert can have multiple tags.

### Q5: Most Complex Database Code
Project: TB Medical Research AIP Workflow
Link:https://github.com/amudhan105/Research_palentirTB/blob/main/app.py
Why Complex:2 Databases used. Databricks Unity Catalog for Gold tables gold_chunks, gold_entities, gold_chunk_entity_join with PK/FK. MySQL for operational write-back table article_reviews. app.py reads from Databricks with SELECT and writes to MySQL with INSERT ... ON DUPLICATE KEY UPDATE. Credentials are in st.secrets / env vars, not hardcoded.

---

## Problem Statement 02

### 1. Self Rating - LLM, Deep Learning, AI, ML

| Topic | Rating | Reason |
| --- | --- | --- |
| LLM | B | I can build RAG, chatbots, agents with LangChain / Hugging Face. Can code under supervision for production optimization. |
| AI | B | I understand AI Agents, Prompt engineering, guardrails, and AI workflows. Building Projects independently. |
| ML | B | I can build classification / regression models with scikit-learn, do data cleaning, evaluation. Need supervision for advanced tuning. |
| Deep Learning | C | I have basic understanding of Neural Networks, CNN. Have not built large DL models independently yet. Learning now. |

### 2. Key Architectural Components to Create a Chatbot Based on LLM

A chatbot is not just LLM API call. It is a full system:

Flow: User -> UI -> Guardrails -> Memory -> Retrieval (RAG) -> LLM -> Tools -> Guardrails -> Response

1. Frontend / Interface: Web chat, WhatsApp, or API. Sends user query.
2. Input Guardrails / Security Layer: Most important for companies. Block prompt injection, jailbreak, PII, abusive content. Check rate limit.
3. Conversation Memory: Short-term (last 5-10 messages) + Long-term (user profile, summary). Use Redis or DB.
4. Intent + Retrieval (RAG): If question needs knowledge, embed query -> search Vector DB -> get relevant docs -> give to LLM as Context. This reduces hallucination.
5. LLM Orchestration: Core brain. Use LangChain / LangGraph. Handles prompt template, function calling, tool selection.
6. Tools / Agents: Calculator, Web Search, Database query, API calls. LLM decides which tool to use.
7. Output Guardrails: Filter output, remove PII, check factuality, and add citations.
8. Backend & Observability:FastAPI, logging, monitoring prompts, tokens, latency, cost, user feedback.

My Approach:Start with simple LLM + Prompt, then add Memory, then add RAG, then add Tools, then add Guardrails & Evaluation. Never deploy without evaluation and security layer.

### 3. Vector Databases - Explanation and Selection

What is Vector Database? Normal DB searches by exact keyword. Vector DB searches by meaning.

Example: User asks "How to Secure AI" and document says "Protecting LLM systems". Normal DB will not match. Vector DB converts both to numbers (embeddings = list of 768/1536 numbers) and finds similar meaning using cosine similarity.

How it works:Text -> Embedding Model (OpenAI / HuggingFace) -> Vector -> Stored with metadata -> Query vector compared -> Top K similar results returned.

Hypothetical Problem: Secure Internal Knowledge Chatbot for companies - employees ask about security policies, cloud security docs. Data is private, must be secure, needs access control, and must run on AWS.

My Choice: pgvector (PostgreSQL + pgvector)

| Factor | pgvector | Pinecone | FAISS |
| --- | --- | --- | --- |
| Security | Best - data stays in own VPC, row-level access | Cloud, data leaves VPC | Local but no DB features |
| Cost | Low - use existing Postgres | High | Free but need to manage |
| Filtering | SQL + Vector in one query e.g. WHERE dept='security' | Good but separate | Very hard |
| Production | Easy, ACID, backup | Easy but vendor lock-in | Hard to scale |

FAISS is fast but it is just a library, not a database. No authentication, no persistence, no filtering. Not good for secure enterprise. Pinecone is good for prototype, but for enterprise security product, customer data should not go to third-party cloud.

**Conclusion:** For secure, cost-effective, production system - pgvector. For quick prototype - Chroma. For massive scale 100M+ vectors - Pinecone / Qdrant.

---

## Problem Statement 03 - Project I Am Proud Of

Project: TB Medical Research AIP Workflow
Link:https://github.com/amudhan105/Research_palentirTB

Why It's Hard:
1. It is hard because I had to connect 3 systems together. Databricks for AI, MySQL for reviews, Streamlit for UI and make them work in real-time.
2. It is hard because I had to design Chunks <-> Entities tables with PK/FK and build RAG Q&A that gives answers with citations, not hallucination.
3. It is hard because medical data is sensitive, so I had to keep tokens in Secrets, not in code, and handle SQL safety.

---

## How To Run
pip install requests matplotlib

python Problem_statement01/task_1_api_to_sqlite.py

python Problem_statement01/task_2_student_test_score.py

python Problem_statement01/task_3_csv_to_database.py
