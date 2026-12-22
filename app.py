import streamlit as st
from src.recommend import movies, recommend, find_title

st.set_page_config(page_title="Movie Recommender", page_icon="🎬")
st.title("🎬 Movie Recommendation System")

typed = st.text_input("Type a movie name (spelling mistakes OK)")
picked = st.selectbox("...or choose from the list", movies.title)
method = st.radio("Method", ["content", "hybrid", "collaborative"], horizontal=True)
n = st.slider("How many?", 5, 10, 5)
genres = sorted({g for x in movies.genres for g in x.split()})
genre = st.selectbox("Genre filter", ["All"] + genres)
min_rating = st.slider("Minimum rating", 0.0, 5.0, 0.0, 0.5)

if st.button("Recommend"):
    query = typed or picked
    result = recommend(query, n, method, None if genre == "All" else genre, min_rating)
    if result is None:
        st.error(f"'{query}' not found. Try another name.")
    elif result.empty:
        st.warning("No movies match these filters.")
    else:
        st.success(f"Because you like {find_title(query)}:")
        for row in result.itertuples():
            st.subheader(row.title)
            st.caption(f"{row.genres} · ⭐ {row.rating} · similarity {row.score:.2f}")
            st.write(row.description.capitalize() + ".")
    st.caption("Ratings are generated sample data, not real user ratings.")
