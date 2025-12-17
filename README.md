# nlp-to-sql-chatbot
Natural language to SQL chatbot using FastAPI and Mistral AI
<img width="1236" height="689" alt="image" src="https://github.com/user-attachments/assets/c3950fae-951a-4632-aacf-57af8fd779e1" />
flowchart TD
    A[User enters question] --> B[Frontend Chat UI]
    B --> C[FastAPI Backend]
    C --> D[Mistral LLM<br/>Text to SQL]
    D --> E[SQL Safety Check<br/>SELECT only]
    E --> F[SQLite Database]
    F --> G[Query Result]
    G --> C
    C --> H[Frontend Displays Result]
