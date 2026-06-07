from flask import Flask, render_template, request

from src.preprocess import clean_text
from src.kmp import kmp_search
from src.rabin_karp import rabin_karp_search
from src.similarity import calculate_similarity
from src.ngram import generate_ngrams

import webbrowser

app = Flask(__name__)


def read_uploaded_file(file):

    data = file.read()

    try:
        return data.decode("utf-8")

    except UnicodeDecodeError:

        try:
            return data.decode("latin-1")

        except Exception:
            return data.decode(
                "utf-8",
                errors="ignore"
            )


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/detect', methods=['POST'])
def detect():

    try:

        original_file = request.files['original']
        submitted_file = request.files['submitted']

        original_text = clean_text(
            read_uploaded_file(original_file)
        )

        submitted_text = clean_text(
            read_uploaded_file(submitted_file)
        )

        words1 = original_text.split()
        words2 = submitted_text.split()

        phrases1 = generate_ngrams(words1, 5)
        phrases2 = generate_ngrams(words2, 5)

        search_text = " | ".join(phrases2)

        matched_phrases = []

        for phrase in phrases1:

            kmp_match = kmp_search(
                search_text,
                phrase
            )

            rk_match = rabin_karp_search(
                search_text,
                phrase
            )

            if kmp_match or rk_match:
                matched_phrases.append(phrase)

        matched_phrases = list(set(matched_phrases))

        similarity = calculate_similarity(
            phrases1,
            phrases2
        )

        if similarity < 30:
            risk = "LOW"
        elif similarity < 70:
            risk = "MEDIUM"
        else:
            risk = "HIGH"

        return render_template(
            "result.html",
            similarity=round(similarity, 2),
            risk=risk,
            matches=matched_phrases,
            total_matches=len(matched_phrases),
            original_words=len(words1),
            submitted_words=len(words2)
        )

    except Exception as e:

        return f"""
        <h1>Error Occurred</h1>
        <p>{str(e)}</p>
        """


if __name__ == "__main__":

    webbrowser.open(
        "http://127.0.0.1:5000"
    )

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )