# Resume & Job Description Analyzer

An AI-powered application that analyzes resumes against job descriptions using **Retrieval-Augmented Generation (RAG)**, semantic search, and ATS-oriented matching techniques.

The goal is to help job seekers understand how well their resume matches a target role, identify missing skills, and make evidence-based improvements.

---

## Overview

Finding out whether a resume matches a job description can be difficult. This project automates parts of that process by allowing users to upload a resume and a job description in PDF format and analyze the match.

The application provides a web interface, authenticated user access, document processing, resume analysis, and an interactive document chat interface.

## Features

- **User Authentication:** Registration and login with JWT-based authentication.
- **Password Recovery:** Forgot-password and password-reset functionality.
- **PDF Upload:** Upload resumes and job descriptions.
- **Document Validation:** Validate uploaded documents before processing.
- **Resume Analysis:** Analyze a resume against a selected job description.
- **Skill Matching:** Identify relevant and missing skills.
- **Keyword Analysis:** Examine important keywords and requirements.
- **Experience Matching:** Evaluate experience relevance.
- **Education Matching:** Compare educational qualifications.
- **RAG Pipeline:** Retrieve relevant document context for analysis.
- **Semantic Search:** Use embeddings and vector search for document retrieval.
- **Hybrid Retrieval:** Combine retrieval techniques to improve relevant context selection.
- **Interactive Chat:** Ask questions about uploaded resume and job description documents.
- **Resume Improvement:** Generate suggestions to improve resume relevance.
- **Resume Generation:** Support ATS-oriented resume improvement and generation workflows.

*Feature availability may depend on the configured backend services and model settings.*

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | Next.js, React, Tailwind CSS |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Vector Database | ChromaDB |
| Cache | Redis |
| AI / NLP | Transformers, Sentence Transformers |
| Embeddings | all-MiniLM-L6-v2 |
| Retrieval | RAG, semantic search, hybrid retrieval, reranking |
| Authentication | JWT, password hashing |
| PDF Processing | PyPDF |
| Deployment / Containers | Docker, Docker Compose |
| API Documentation | FastAPI Swagger UI |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Next.js Frontend]
    B --> C[FastAPI Backend]
    C --> D[JWT Authentication]
    C --> E[PDF Processing]
    E --> F[Resume and JD Extraction]
    F --> G[Embedding Generation]
    G --> H[ChromaDB]
    H --> I[RAG Retrieval]
    I --> J[Analysis and Matching]
    J --> K[Results and Suggestions]
    C --> L[PostgreSQL]
    C --> M[Redis Cache]
    C --> N[LLM / Model Services]
    K --> B
```

## Project Structure

```text
resume-jd-analyzer/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── auth.py
│   │   │   ├── resume.py
│   │   │   ├── jd.py
│   │   │   ├── analysis.py
│   │   │   └── chat.py
│   │   │
│   │   ├── database/
│   │   ├── models/
│   │   ├── services/
│   │   ├── utils/
│   │   └── main.py
│   │
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   └── app/
│   │       ├── page.js
│   │       ├── layout.js
│   │       └── globals.css
│   │
│   ├── package.json
│   └── Dockerfile
│
├── screenshots/
│   └── agensi/
│
├── chroma_db/
├── docker-compose.yml
└── README.md
```

## Getting Started

### Prerequisites

Install the following:

- Python 3.13
- Node.js and npm
- Docker and Docker Compose
- Git

Additional model services may be required depending on your backend configuration.

### 1. Clone the repository

```bash
git clone https://github.com/reniguntlaseenu/resume-jd-analyzer.git

cd resume-jd-analyzer
```

### 2. Configure environment variables

Create and configure the required environment files:

- `backend/.env`
- `backend/.env.docker`

Do not commit these files or share their secret values.

Configure the database credentials, JWT secret, frontend URL, email settings if password recovery is enabled, and any required AI model settings.

For Docker Compose, the PostgreSQL credentials must match the values configured in `backend/.env.docker`.

### 3. Start the application using Docker

From the project root:

```bash
docker compose --env-file backend/.env.docker -f docker-compose.yml up --build
```

The Docker Compose setup starts:

- PostgreSQL
- Redis
- FastAPI backend
- Next.js frontend

### 4. Access the application

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| Swagger API Docs | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |

### 5. Stop the application

```bash
docker compose --env-file backend/.env.docker -f docker-compose.yml down
```

To also remove persistent Docker volumes, use `-v` only if you intentionally want to delete the stored database and cache data.

## API Endpoints

The backend is built with FastAPI.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Authenticate a user |
| POST | `/auth/forgot-password` | Request password recovery |
| POST | `/auth/reset-password` | Reset password |
| POST | `/resumes/upload` | Upload a resume |
| POST | `/jds/upload` | Upload a job description |
| POST | `/analysis/` | Analyze resume against JD |
| GET | `/analysis/{analysis_id}` | Retrieve analysis |
| POST | `/chat/` | Ask questions about documents |

Protected endpoints require the appropriate authentication token.

For request parameters, response formats, and interactive testing, visit:

http://localhost:8000/docs

## AI Agent Skill Publication

The Resume JD Analyzer is also published as an AI Agent Skill on the Agensi marketplace.

The skill helps users:

- Compare resumes with job descriptions.
- Calculate evidence-based match scores.
- Identify missing skills and keywords.
- Receive honest resume improvement suggestions.

**Explore the published skill:**

[Resume JD Analyzer on Agensi](https://www.agensi.io/skills/resume-jd-analyzer)

**Creator Profile:**

[Reniguntla Seenu on Agensi](https://www.agensi.io/creators/reniguntla-seenu)

### Agensi Marketplace Screenshots

![Agensi Skill Listing](screenshots/agensi/skill.png)

![Agensi Skill Preview](screenshots/agensi/preview.png)

![Agensi Use Case](screenshots/agensi/usecase.png)

*These images show the published AI Agent Skill listing, not the application's web interface.*

## Security

- Environment files containing credentials should never be committed.
- Uploaded documents may contain personal information. Use appropriate access controls.
- Protected API endpoints require authentication.
- Avoid sharing real resumes or sensitive documents in public repositories.

## Future Improvements

- Add more comprehensive automated testing.
- Improve analysis evaluation and scoring validation.
- Enhance retrieval quality and reduce irrelevant context.
- Improve deployment and monitoring.
- Add more application screenshots and a live demonstration.

## Author

**Reniguntla Seenu**

B.Tech Computer Science and Engineering

GitHub: [@reniguntlaseenu](https://github.com/reniguntlaseenu)

Agensi: [Creator Profile](https://www.agensi.io/creators/reniguntla-seenu)

---

If you find this project interesting, consider giving the repository a ⭐.
