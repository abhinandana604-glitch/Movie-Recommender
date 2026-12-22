# Movie Recommendation System
Suggests 5-10 similar movies using TF-IDF + cosine similarity, with optional item-based collaborative filtering and a hybrid mode.

## Run
    pip install -r requirements.txt
    streamlit run app.py

## How it works
1. Genres and description are combined into one text per movie.
2. TF-IDF turns text into vectors; cosine similarity ranks movies.
3. Collaborative mode compares movies by how users rated them.
4. Hybrid = 0.7 content + 0.3 collaborative.

## Features
Fuzzy title search, genre and minimum-rating filters, not-found handling.

## Data
A small hand-made list of 42 well-known movies. `ratings.csv` is synthetic (generated with a fixed seed), for demonstration only.

## Future work
Larger dataset (MovieLens / TMDB 5000), TMDB posters.
