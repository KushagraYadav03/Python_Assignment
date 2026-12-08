# Problem Statement 2

## 1. Self-assessment

I have been working with LLM APIs and prompts, along with some RAG-based setups, and that side of things feels more natural to me. I would rate myself B in LLM and Deep Learning. AI overall is A because I can put together complete applications using Python, APIs and backend services.

ML is B since I have worked on data cleaning, feature preparation and model evaluation, but I have not explored advanced model training much yet.

It is easier for me to build AI-based applications than to train models from scratch. I am also trying to learn more about model optimization and advanced training techniques, although I still have a lot to explore in that area.

## 2. Key architectural components of an LLM-based chatbot

When putting together an LLM-based chatbot, I think different components should handle different parts of the process.

### Main components

1. **User Interface:** This is where users can send messages and receive answers from the chatbot.
2. **Backend / API:** It connects the different parts of the application and handles incoming requests.
3. **Authentication:** Checks who is using the chatbot and what information they are allowed to access.
4. **Conversation Manager:** Keeps previous messages so that the chatbot can understand follow-up questions.
5. **RAG System:** Searches company documents using embeddings and a vector database to find relevant information.
6. **Prompt Builder:** Combines the user's question, instructions and retrieved document chunks into a prompt.
7. **LLM:** Uses the prompt and available context to generate an answer.
8. **Response Validation:** Checks the generated response and makes sure relevant sources are included.
9. **Database & Monitoring:** Stores application data and helps track errors, response times and API usage.

### Request flow

```text
User Message
     |
Authentication
     |
Load Conversation History
     |
Safety Checks
     |
RAG Retrieval
     |
Build Prompt
     |
LLM Response
     |
Validate Response
     |
Show Answer to User
```

For a company chatbot, I think using RAG makes more sense than retraining an LLM whenever company documents change.

The process starts with collecting documents and splitting them into smaller chunks. An embedding model converts these chunks into numerical representations, which are then stored in a vector database.

When a user asks something, the chatbot converts that question into an embedding and searches for relevant chunks. The retrieved information is added to the prompt and sent to the LLM, which generates an answer using that context.

This way, the chatbot can answer questions based on company-specific information without having to retrain the model whenever documents are updated.

### Security considerations

- Verify the user's identity before allowing access.
- Make sure users can only access documents they have permission to view.
- Apply access rules during document retrieval, not just after generating