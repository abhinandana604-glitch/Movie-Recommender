from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"

def load_movies():
    m = pd.read_csv(DATA / "movies.csv").fillna("").drop_duplicates("title").reset_index(drop=True)
    # genres repeated so they weigh more than description words
    m["text"] = (m.genres + " " + m.genres + " " + m.description).str.lower()
    return m
