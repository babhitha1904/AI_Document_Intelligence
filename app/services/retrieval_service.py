
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Common abbreviations used in academic PDFs
ABBREVIATIONS = {
    "nlp": "natural language processing",
    "ml": "machine learning",
    "ai": "artificial intelligence",
    "dl": "deep learning",
    "ir": "information retrieval",
    "cnn": "convolutional neural network",
    "rnn": "recurrent neural network"
}


def expand_question(question):
    words = question.lower().split()
    expanded = question

    for word in words:
        clean_word = re.sub(r"[^a-z0-9]", "", word)

        if clean_word in ABBREVIATIONS:
            expanded += " " + ABBREVIATIONS[clean_word]

    return expanded


def create_chunks(pages, chunk_size=1200, overlap=200):
    chunks = []

    for item in pages:
        text = item["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "page": item["page"]
                })

            if end >= len(text):
                break

            start = end - overlap

    return chunks


def search_document(chunks, question, top_k=5):

    if not chunks or not question.strip():
        return []

    expanded_question = expand_question(question)

    texts = [chunk["text"] for chunk in chunks]

    try:
        # Word-based matching
        word_vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True,
            max_features=20000
        )

        word_matrix = word_vectorizer.fit_transform(texts)
        word_query = word_vectorizer.transform(
            [expanded_question]
        )

        word_scores = cosine_similarity(
            word_query,
            word_matrix
        )[0]

        # Character-based matching helps with word variations
        char_vectorizer = TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(3, 5),
            sublinear_tf=True,
            max_features=20000
        )

        char_matrix = char_vectorizer.fit_transform(texts)
        char_query = char_vectorizer.transform(
            [expanded_question]
        )

        char_scores = cosine_similarity(
            char_query,
            char_matrix
        )[0]

        # Combine both relevance scores
        combined_scores = (
            0.75 * word_scores +
            0.25 * char_scores
        )

    except ValueError:
        return []

    ranked = sorted(
        enumerate(combined_scores),
        key=lambda item: item[1],
        reverse=True
    )

    results = []

    for index, score in ranked[:top_k]:

        if score > 0.01:
            results.append({
                "text": chunks[index]["text"],
                "page": chunks[index]["page"],
                "score": round(float(score), 3)
            })

    return results
