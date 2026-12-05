# DocuMind AI – AI-Powered Document Intelligence and Research Assistant

DocuMind AI is an AI-powered web application designed to simplify document understanding and research. It enables users to upload PDF documents, generate automatic summaries, and ask questions based on document content using locally running AI.

## Key Features

- **PDF Upload:** Upload PDF documents for analysis.
- **Text Extraction:** Extract text from PDF files using PyMuPDF.
- **AI Summarization:** Generate meaningful summaries of uploaded documents.
- **Document Question Answering:** Ask questions and receive answers based on document content.
- **Smart Retrieval:** Retrieve relevant information using TF-IDF vectorization.
- **Source References:** Display page-based references to help users locate information.
- **Offline AI:** Generate responses using a locally running Llama 3.2 (1B) model through Ollama.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| AI Model | Llama 3.2 (1B), Ollama |
| Machine Learning | Scikit-learn, TF-IDF |
| PDF Processing | PyMuPDF |

## System Requirements

- Python 3.10 or later
- Windows / Linux
- Ollama installed
- Minimum 8 GB RAM recommended
- Llama 3.2 (1B) model

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/babhitha1904/AI_Document_Intelligence.git
```

**2. Navigate to the project folder**

```bash
cd AI_Document_Intelligence
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment (Windows)**

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Install and download the Ollama model**

Install Ollama from https://ollama.com and run:

```bash
ollama pull llama3.2:1b
```

**7. Run the application**

```bash
python main.py
```

**8. Open in your browser**

```text
http://127.0.0.1:5000
```

## Project Workflow

1. User uploads a PDF document.
2. The application extracts text and page information.
3. TF-IDF retrieves relevant document content.
4. Ollama processes the retrieved context using the local Llama model.
5. The application generates summaries and answers user questions.

## Future Enhancements

- Support for multiple document formats.
- Improved document search and retrieval.
- Conversation history for uploaded documents.
- Enhanced user interface and document analytics.

## Author

**P Babhitha**  
B.Tech – Computer Science and Engineering (AI & ML)


