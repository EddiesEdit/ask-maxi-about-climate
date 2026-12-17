# Ask Maxi About Climate 

**An AI-powered Climate Information Retrieval System built with LangChain and Streamlit.**

Ask Maxi About Climate is a Retrieval-Augmented Generation (RAG) application designed to help users retrieve and understand climate-related information from PDF documents.

The application combines document processing, retrieval, and Large Language Models (LLMs) to provide answers grounded in the available climate knowledge base.

## Project Overview

Finding relevant information in lengthy climate reports and documents can be time-consuming. Ask Maxi About Climate aims to make this information easier to access through a conversational interface.

Instead of manually searching through PDF documents, users can ask questions and receive responses based on information retrieved from the available documents.

## Current Features — V1

- **PDF Document Processing:** Extracts text from climate-related PDF documents.
- **Text Splitting:** Splits extracted content into smaller chunks for retrieval.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant document information to support question answering.
- **LLM Integration:** Uses LangChain integrations to connect with language models.
- **Conversational Interface:** Provides a Streamlit interface for interacting with the climate knowledge base.

## Technology Stack

| Technology               | Purpose                                      |
| ------------------------ | -------------------------------------------- |
| Python 3.12+             | Core programming language                    |
| LangChain                | LLM application development and RAG          |
| LangChain Core           | Core components and document abstractions    |
| LangChain OpenAI         | Language model and embedding integration     |
| LangChain Text Splitters | Document chunking                            |
| PyPDF                    | PDF text extraction                          |
| Streamlit                | User interface                               |
| UV                       | Python dependency and environment management |

## Project Structure

```text
ask-maxi-about-climate/
│
├── pdfs/
│   ├── climate_change.pdf
│   └── global_warming.pdf
│
├── filereader.py
├── indexing.py
├── main.py
├── prompts.py
├── tool.py
│
├── .env.example
├── .gitignore
├── .python-version
├── README.md
├── pyproject.toml
└── uv.lock
```

## Getting Started

### Prerequisites

- Python 3.12.10 or later
- UV package manager
- An OpenAI API key if required by your configured model and embedding integrations

### 1. Clone the Repository

```bash
git clone https://github.com/EddiesEdit/ask-maxi-about-climate.git

cd ask-maxi-about-climate
```

### 2. Install Dependencies

This project uses UV for dependency management.

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

Use the environment variable names expected by the application configuration.

Never commit your actual `.env` file or expose API credentials.

### 4. Run the Application

Launch the Streamlit application:

```bash
uv run streamlit run main.py
```

Open the local URL provided by Streamlit in your browser.

## How It Works

The V1 application follows a basic RAG workflow:

1. **Document Ingestion:** Climate-related PDF documents are loaded.
2. **Text Extraction:** Text is extracted from the PDF files.
3. **Text Splitting:** Extracted text is divided into manageable chunks.
4. **Indexing and Retrieval:** Document content is prepared for searching and relevant information is retrieved.
5. **Response Generation:** Retrieved context is used by the language model to generate responses.
6. **User Interaction:** Users interact with the system through the Streamlit interface.

## Project Roadmap

### V1 — Initial RAG Implementation

- [x] PDF document processing
- [x] LangChain-based RAG implementation
- [x] Streamlit user interface
- [ ] Public GitHub release

### V2 — Agentic RAG and Engineering Improvements

- [ ] Introduce LangGraph for workflow orchestration.
- [ ] Implement stateful retrieval workflows.
- [ ] Add automated testing with pytest.
- [ ] Build a RAG evaluation pipeline.
- [ ] Evaluate retrieval relevance and answer quality.
- [ ] Improve error handling and reliability.
- [ ] Introduce observability and tracing.

## Project Status

**Current Stage: V1 — Initial Working Implementation**

Ask Maxi About Climate is an evolving AI engineering project. Future versions will focus on improving retrieval quality, workflow orchestration, testing, evaluation, and production readiness.

## Author

**Endurance Ogashi**

AI Engineer | Agentic AI | LLM Applications | Production AI Systems

- GitHub: [https://github.com/EddiesEdit](https://github.com/EddiesEdit)
- LinkedIn: [https://linkedin.com/in/endurance-ogashi/](https://linkedin.com/in/endurance-ogashi/)
- CV: [https://enduranceogashi.cv](https://enduranceogashi.cv)

## License

This project is intended for educational and engineering development. A formal open-source license will be specified before public distribution.
