# Problem Statement 3

## Project I am proud of: RepoPilot-AI

**AI-assisted repository analysis and code review tool**

GitHub: https://github.com/KushagraYadav03/RepoPilot-AI

RepoPilot-AI is a project I built to explore how AI can help developers understand and review code repositories. It uses the GitHub API to fetch repository information and Git to clone repositories for deeper analysis.

The code is split into smaller chunks, converted into embeddings and stored in a vector database so relevant code context can be retrieved when needed. I used Python and FastAPI for the backend, PostgreSQL for application data, Qdrant for vector storage and LangGraph to manage different steps of the workflow.

It was a fun but challenging backend project because there were quite a few things to handle beyond simply connecting an LLM to an application.

## What makes this project difficult

1. **Repository analysis:** Analyzing a code repository is not that simple because files come in different programming languages, formats and sizes. We had to handle code chunking carefully so that useful context was not lost and the embeddings contained meaningful information.

2. **Building AI features:** An AI code review feature is not just about making one call to an LLM. We need proper retrieval, relevant context, prompt building and a workflow to manage different steps. Validation and error handling are also important to make the responses useful.

3. **Backend complexity:** Since this is a backend-heavy application, there are other things to manage as well, like database consistency, errors from third-party APIs, resource limits and secure code execution. Handling all these parts together made the project challenging.