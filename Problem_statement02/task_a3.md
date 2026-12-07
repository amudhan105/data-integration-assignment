# Problem Statement02 - Assignment 3

## Vector Databases - Explaination and Selection

Vector Database:
   Normal DB searches by exact keyword . Vector DB searches by meaning.

Example:
   User asks " How to Secure AI " and document says "Protecting LLM systems". normal db will not match. Vector DB converts both to numbers (embeddings = list of 768/1536 numbers and finds similar meaning using cosine similiarity.)

How it works:  text changes to embedding model (OpenAI/HuggingFace) -> stored with metadata -> Query vector BB compared -> Top k similar results returned.

Hypothetical problem: I want to build a secure Internal Knowledge Chatbot for companies if employees ask about security policies, cloud security docs. Data is private.must be secure. needs access control, and must run on AWS.

My Choice: pgvector (PostgreSQL+pgvector)

Why I choose pgvector over pinecone / FAISS / chroma:

security: pgvector is best, data stays in own VPC , row-level access, Pinecone is a cloud based and data leaves VPC. FAISS is Local but no DB features.

cost: pgvector is low use existing postgres. pinecone is high and FAISS is free but no manage

Filtering: pgvector is combine SQL and vector in one query -e.g WHERE dept='security'. pincone is good but separate. FAISS is very hard

Production: pgvector is easy to maintain, ACID, backup. Pincone is also easy but vendor lock-in. FAISS is hard to scale

FAISS is fast but it is just a library, not a database. No authentication, no persistence, no filtering. Not good for secure enterprise.
Pinecone is good for prototype, but for enterprises security product, customer data shoild not go to third-party cloud.

My Conclusion: For Secure, cost-effective, production system-pgvector. For quick prototype - chroma. For massive scale 100M+ vectors - Pinecone / Qdrant.
