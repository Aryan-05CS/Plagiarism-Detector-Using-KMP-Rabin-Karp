def generate_ngrams(words, n=3):

    ngrams = []

    for i in range(len(words) - n + 1):
        phrase = " ".join(words[i:i+n])
        ngrams.append(phrase)

    return ngrams