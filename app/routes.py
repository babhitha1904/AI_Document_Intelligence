
import os
import uuid

from flask import (
    Blueprint,
    render_template,
    request,
    jsonify,
    session,
    current_app
)
from werkzeug.utils import secure_filename

from app.services.pdf_service import extract_pdf_text
from app.services.retrieval_service import (
    create_chunks,
    search_document
)
from app.services.ollama_service import (
    answer_from_document,
    summarize_document
)

main = Blueprint("main", __name__)
DOCUMENTS = {}


@main.route("/")
def home():
    return render_template("index.html")


@main.route("/upload-page")
def upload_page():
    return render_template("upload.html")


@main.route("/chat")
def chat_page():
    return render_template("chat.html")


@main.route("/summary-page")
def summary_page():
    return render_template("summary.html")


@main.route("/upload", methods=["POST"])
def upload_pdf():

    if "pdf" not in request.files:
        return jsonify({"error": "Please select a PDF file."}), 400

    file = request.files["pdf"]

    if not file.filename:
        return jsonify({"error": "No file selected."}), 400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are allowed."}), 400

    original_name = secure_filename(file.filename)

    if not original_name:
        return jsonify({"error": "Invalid filename."}), 400

    doc_id = str(uuid.uuid4())
    saved_name = f"{doc_id}_{original_name}"

    upload_path = os.path.join(
        current_app.config["UPLOAD_FOLDER"],
        saved_name
    )

    try:
        file.save(upload_path)

        pages = extract_pdf_text(upload_path)

        if not pages:
            os.remove(upload_path)
            return jsonify({
                "error": (
                    "No readable text found. "
                    "Scanned PDFs need OCR support."
                )
            }), 400

        chunks = create_chunks(pages)

        DOCUMENTS[doc_id] = {
            "filename": original_name,
            "pages": pages,
            "chunks": chunks
        }

        # Remove previous document from this browser session
        old_doc_id = session.get("doc_id")

        if old_doc_id and old_doc_id != doc_id:
            DOCUMENTS.pop(old_doc_id, None)

        session["doc_id"] = doc_id

        return jsonify({
            "message": "PDF uploaded successfully!",
            "filename": original_name,
            "pages": len(pages),
            "chunks": len(chunks)
        })

    except Exception:
        current_app.logger.exception("PDF upload failed")

        if os.path.exists(upload_path):
            os.remove(upload_path)

        return jsonify({
            "error": "Unable to process this PDF."
        }), 500


@main.route("/ask", methods=["POST"])
def ask_question():

    doc_id = session.get("doc_id")

    if not doc_id or doc_id not in DOCUMENTS:
        return jsonify({
            "error": "Please upload a PDF first."
        }), 400

    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    document = DOCUMENTS[doc_id]

    try:
        results = search_document(
            document["chunks"],
            question,
            top_k=5
        )

        if not results:
            return jsonify({
                "answer": (
                    "I could not find sufficiently relevant "
                    "information in the uploaded PDF to answer "
                    "this question."
                ),
                "sources": []
            })

        # Keep the context within a manageable size
        context_parts = []
        total_length = 0
        max_context_length = 6500

        for item in results:
            part = (
                f"[Page {item['page']}]\n"
                f"{item['text']}"
            )

            if total_length + len(part) > max_context_length:
                remaining = max_context_length - total_length

                if remaining > 100:
                    context_parts.append(part[:remaining])

                break

            context_parts.append(part)
            total_length += len(part)

        context = "\n\n".join(context_parts)

        answer = answer_from_document(
            question,
            context
        )

        sources = [
            {
                "page": item["page"],
                "relevance": item["score"]
            }
            for item in results
        ]

        return jsonify({
            "answer": answer,
            "sources": sources
        })

    except Exception:
        current_app.logger.exception(
            "AI question answering failed"
        )

        return jsonify({
            "error": (
                "AI could not generate an answer. "
                "Check Ollama and try again."
            )
        }), 503


@main.route("/summary", methods=["GET"])
def document_summary():

    doc_id = session.get("doc_id")

    if not doc_id or doc_id not in DOCUMENTS:
        return jsonify({
            "error": "Please upload a PDF first."
        }), 400

    try:
        pages = DOCUMENTS[doc_id]["pages"]

        full_text = "\n\n".join(
            f"Page {page['page']}:\n{page['text']}"
            for page in pages
        )

        summary = summarize_document(full_text)

        return jsonify({
            "summary": summary
        })

    except Exception:
        current_app.logger.exception(
            "AI summary generation failed"
        )

        return jsonify({
            "error": (
                "Unable to generate summary. "
                "Check Ollama and try again."
            )
        }), 503


@main.route("/reset", methods=["POST"])
def reset_document():

    doc_id = session.pop("doc_id", None)

    if doc_id:
        DOCUMENTS.pop(doc_id, None)

    return jsonify({
        "message": "Current document session has been reset."
    })

