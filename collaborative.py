import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from .preprocess import DATA

def item_similarity(movies):
    """Item-based filtering on mean-centred user ratings."""
    r = pd.read_csv(DATA / "ratings.csv")
    p = r.pivot_table(index="movieId", columns="userId", values="rating")
    p = p.sub(p.mean(axis=0), axis=1).fillna(0).reindex(movies.movieId, fill_value=0)
    return cosine_similarity(p)
