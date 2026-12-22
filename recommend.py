from difflib import get_close_matches
from .preprocess import load_movies
from .content_based import build_similarity
from .collaborative import item_similarity

movies = load_movies()
content = build_similarity(movies)
collab = item_similarity(movies)

def find_title(name):
    """Exact, partial, then fuzzy match. Returns None if nothing is close."""
    name = name.strip().lower()
    if not name:
        return None
    lower = {t.lower(): t for t in movies.title}
    if name in lower:
        return lower[name]
    part = [t for k, t in lower.items() if name in k]
    if part:
        return part[0]
    close = get_close_matches(name, list(lower), n=1, cutoff=0.6)
    return lower[close[0]] if close else None

def recommend(name, n=5, method="content", genre=None, min_rating=0.0):
    title = find_title(name)
    if title is None:
        return None
    i = movies.index[movies.title == title][0]
    scores = {"content": content, "collaborative": collab,
              "hybrid": 0.7 * content + 0.3 * collab}[method][i]
    out = movies.assign(score=scores).drop(i)
    if genre:
        out = out[out.genres.str.split().apply(lambda g: genre in g)]
    out = out[out.rating >= min_rating]
    return out.nlargest(n, "score")[["title", "genres", "rating", "description", "score"]]
