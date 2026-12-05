
import json
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


def generate_ai_response(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "keep_alive": "5m",
        "options": {
            "temperature": 0.1,
            "num_ctx": 4096,
            "num_predict": 400,
            "top_p": 0.8
        }
    }

    data = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=240) as response:
            result = json.loads(
                response.read().decode("utf-8")
            )

        answer = result.get("response", "").strip()

        if not answer:
            raise RuntimeError("AI returned an empty response.")

        return answer

    except urllib.error.URLError as error:
        raise RuntimeError(
            "Cannot connect to Ollama. Make sure Ollama is running."
        ) from error

    except TimeoutError as error:
        raise RuntimeError(
            "AI response timed out. Try a shorter question or document."
        ) from error


def answer_from_document(question, context):

    prompt = f"""
You are DocuMind AI, an intelligent PDF research assistant.

Your task is to answer the user's question using the DOCUMENT CONTENT below.

IMPORTANT RULES:

1. Read all the supplied document content carefully.
2. Identify the information that answers the question.
3. Give a direct and useful answer in simple English.
4. Explain concepts clearly with important details.
5. Use bullet points when appropriate.
6. Do not give unrelated general information.
7. Do not invent facts, names, definitions or numbers.
8. If the document contains partial information, answer using that
   information and clearly mention what is missing.
9. Say "The answer was not found in the uploaded document"
   ONLY when the supplied content genuinely contains no answer.
10. Never reject an answer merely because the exact wording of
    the question is different from the document wording.

DOCUMENT CONTENT:

{context}

USER QUESTION:

{question}

Write the best possible answer based on the document.
ANSWER:
"""

    return generate_ai_response(prompt)


def summarize_document(text):

    if not text.strip():
        return "No readable text found in the document."

    # Split the document into manageable sections.
    chunk_size = 3500

    sections = [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

    summaries = []

    for number, section in enumerate(sections, start=1):

        prompt = f"""
You are DocuMind AI.

Create a useful summary of this PDF section.

Instructions:
- Use simple English.
- Include important definitions and concepts.
- Preserve important facts and technical terms.
- Use headings and bullet points.
- Do not invent information.
- Avoid repeating the same point.

PDF SECTION {number}:

{section}

SUMMARY:
"""

        summaries.append(generate_ai_response(prompt))

    if len(summaries) == 1:
        return summaries[0]

    combined = "\n\n".join(summaries)

    final_prompt = f"""
You are DocuMind AI.

Combine these section summaries into one well-organized
document summary.

Use:
1. Document Overview
2. Important Concepts
3. Key Points
4. Important Definitions
5. Conclusion

Use simple English and bullet points.
Remove repeated information.
Do not invent facts.

SECTION SUMMARIES:

{combined}

FINAL SUMMARY:
"""

    return generate_ai_response(final_prompt)
 