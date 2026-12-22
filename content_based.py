from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def build_similarity(movies):
    tfidf = TfidfVectorizer(stop_words="english")
    return cosine_similarity(tfidf.fit_transform(movies.text))
