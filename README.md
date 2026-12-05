# DocuMind AI – AI-Powered Document Intelligence and Research Assistant

DocuMind AI is an AI-powered web application designed to simplify document understanding and research. It allows users to upload PDF documents, generate automatic summaries, and ask questions based on document content using locally running AI.

## 🚀 Key Features

- **PDF Upload:** Upload PDF documents for analysis.
- **Text Extraction:** Extract text and page information from PDF files using PyMuPDF.
- **AI Summarization:** Generate meaningful summaries of uploaded documents.
- **Document Question Answering:** Ask questions and receive answers based on uploaded document content.
- **Smart Information Retrieval:** Retrieve relevant document content using TF-IDF vectorization.
- **Page-Based Source References:** Identify relevant pages for retrieved information.
- **Offline AI Processing:** Generate responses using a locally running Llama 3.2 (1B) model through Ollama.

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| AI Model | Llama 3.2 (1B), Ollama |
| Machine Learning | Scikit-learn, TF-IDF |
| PDF Processing | PyMuPDF |
| Development Environment | VS Code |

## 💻 System Requirements

- Python 3.10 or later
- Windows or Linux operating system
- Minimum 8 GB RAM recommended
- Ollama installed
- Llama 3.2 (1B) model

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/babhitha1904/AI_Document_Intelligence.git
```

### 2. Navigate to the Project Folder

```bash
cd AI_Document_Intelligence
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Ollama and Download the AI Model

Download and install Ollama from:

https://ollama.com

Then run:

```bash
ollama pull llama3.2:1b
```

Make sure the Ollama service is running before starting the application.

### 7. Run the Application

```bash
python main.py
```

### 8. Open in Your Browser

```text
http://127.0.0.1:5000
```

## 🔄 Project Workflow

1. User uploads a PDF document through the web application.
2. The system extracts text and page information using PyMuPDF.
3. TF-IDF retrieves relevant information from the extracted document content.
4. The retrieved context is passed to the local Llama model through Ollama.
5. The application generates document summaries and answers user questions.
6. Relevant page references help users locate information in the original PDF.

## 🔮 Future Enhancements

- Support for multiple document formats.
- Improved document search and retrieval techniques.
- Conversation history for uploaded documents.
- Enhanced user interface and document analytics.
- Support for processing multiple documents.

## 👩‍💻 Author

**P Babhitha**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: [@babhitha1904](https://github.com/babhitha1904)

---

⭐ If you find this project interesting, feel free to explore the repository!


