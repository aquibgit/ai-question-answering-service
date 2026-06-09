# AI Question Answering Service

## Project Overview

This project is a simple Retrieval-Augmented Generation (RAG) application built using FastAPI, PostgreSQL, Sentence Transformers, and Google's Gemini model.

The application allows users to store documents, retrieve the most relevant documents based on a question, and generate answers using the retrieved information as context.

The goal of this project was to build a complete AI-powered backend service while following good software engineering practices such as API design, database integration, logging, and containerization.

## Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Sentence Transformers
* Google Gemini
* NumPy
* Docker

## How It Works

1. A document is added through the `/documents` endpoint.
2. The document is converted into an embedding using Sentence Transformers.
3. The embedding and document text are stored in PostgreSQL.
4. When a user asks a question, an embedding is generated for the question.
5. Stored documents are compared using cosine similarity.
6. The most relevant documents are selected.
7. The retrieved context is sent to Gemini.
8. Gemini generates an answer based on the retrieved information.

## Project Structure

```text
ai_qa_project
│
├── app
│   ├── main.py
│   ├── routes.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── embeddings.py
│   ├── retrieval.py
│   ├── llm.py
│   └── logger.py
│
├── tests
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## API Endpoints

### GET /

Checks if the API is running.

### GET /health

Returns the health status of the application.

### POST /documents

Stores a document and generates its embedding.

Example request:

```json
{
  "text": "FastAPI is a modern Python web framework."
}
```

### POST /ask

Retrieves relevant documents and generates an answer.

Example request:

```json
{
  "question": "What is FastAPI?"
}
```

Example response:

```json
{
  "question": "What is FastAPI?",
  "answer": "FastAPI is a modern Python web framework.",
  "sources": [
    "FastAPI is a modern Python web framework."
  ]
}
```

## Setup

### Clone the repository

```bash
git clone <repository-url>
cd ai_qa_project
```

### Create a virtual environment

```bash
python -m venv v3
```

### Activate the environment

Windows:

```bash
v3\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

Create a `.env` file:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/ai_qa
GEMINI_API_KEY=your_api_key
```

### Run the application

```bash
uvicorn app.main:app --reload
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## Running with Docker

Build the image:

```bash
docker build -t ai-qa-service .
```

Run the container:

```bash
docker run -p 8000:8000 --env-file .env ai-qa-service
```

## Logging

Basic logging has been added to track document uploads, question requests, and application errors.

Logs are stored in:

```text
app.log
```

## Notes

* Embeddings are generated using the `all-MiniLM-L6-v2` model.
* Embeddings are stored in PostgreSQL.
* Similarity search is performed using cosine similarity in Python.
* In a production environment, I would use pgvector for more efficient vector search.

## Possible Improvements

* Add pgvector support(could not add due to some technical issue in the computer)
* Add document chunking
* Add authentication
* Add automated tests
* Deploy with CI/CD pipelines
* Improve retrieval quality with reranking

## Author

Aquib Ummer Raof
