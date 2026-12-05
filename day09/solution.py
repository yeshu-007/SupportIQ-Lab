import math

from collections import Counter

CORPUS = [
    ("refund my payment please charge", "billing"),
    ("payment failed card charge declined", "billing"),
    ("where is my package shipping delay", "shipping"),
    ("package not delivered shipping late", "shipping"),
]


def tokenize(text):
    return "".join(c if c.isalnum() else " " for c in text.lower()).split()
    raise NotImplementedError


def tfidf(doc, corpus_texts):
    tokens = tokenize(doc)
    counts = Counter(tokens)
    corpus_terms = [set(tokenize(text)) for text in corpus_texts]

    weights = {}
    for term in sorted(counts):
        tf = counts[term] / len(tokens)
        df = sum(term in terms for terms in corpus_terms)
        idf = math.log((1 + len(corpus_texts)) / (1 + df)) + 1
        weights[term] = round(tf * idf, 4)

    return weights
    raise NotImplementedError


def cosine(a, b):
    dot = sum(weight * b.get(term, 0) for term, weight in a.items())
    length_a = math.sqrt(sum(weight ** 2 for weight in a.values()))
    length_b = math.sqrt(sum(weight ** 2 for weight in b.values()))

    if not length_a or not length_b:
        return 0.0
    return round(dot / (length_a * length_b), 4)
    raise NotImplementedError


def classify(doc, labeled_corpus):
    texts = [text for text, _ in labeled_corpus]
    query = tfidf(doc, texts)

    return min(
        (-cosine(query, tfidf(text, texts)), label)
        for text, label in labeled_corpus
    )[1]
    raise NotImplementedError


    assert tokenize("Refund_my ORDER-123!") == ["refund", "my", "order", "123"]

    weights = tfidf("b a a", ["a b", "a"])
    assert weights == {"a": 0.6667, "b": 0.4685}
    assert list(weights) == ["a", "b"]
    assert tfidf("!!!", ["a"]) == {}

    assert cosine({"a": 1, "b": 1}, {"a": 1}) == 0.7071
    assert cosine({}, {"a": 1}) == 0.0

    assert classify("refund my charge", CORPUS) == "billing"
    assert classify("package shipping delay", CORPUS) == "shipping"
    assert classify("same", [("same", "zebra"), ("same", "alpha")]) == "alpha"
