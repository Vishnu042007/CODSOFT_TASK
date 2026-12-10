import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page configuration
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

# Movie dataset
data = {
    "title": [
        "Avengers",
        "Iron Man",
        "Thor",
        "Titanic",
        "The Notebook",
        "Interstellar",
        "Inception",
        "The Dark Knight",
        "Spider-Man",
        "Doctor Strange"
    ],
    "genre": [
        "action superhero adventure",
        "action superhero sci-fi",
        "action fantasy adventure",
        "romance drama",
        "romance drama",
        "sci-fi adventure drama",
        "sci-fi thriller action",
        "action crime thriller",
        "action superhero adventure",
        "action fantasy superhero"
    ]
}

df = pd.DataFrame(data)

# Convert genres into numerical features
cv = CountVectorizer()
count_matrix = cv.fit_transform(df["genre"])

# Calculate cosine similarity
similarity = cosine_similarity(count_matrix)

# Recommendation function
def recommend_movies(movie_name):
    movie_index = df[
        df["title"] == movie_name
    ].index[0]

    scores = list(enumerate(similarity[movie_index]))

    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = []

    for index, score in scores:
        if index != movie_index:
            recommendations.append(df.iloc[index]["title"])

        if len(recommendations) == 5:
            break

    return recommendations


# Streamlit interface
st.title("🎬 Movie Recommendation System")

st.write(
    "Discover movies you might enjoy "
    "based on your selected movie's genre!"
)

st.divider()

# Movie selection dropdown
selected_movie = st.selectbox(
    "Choose a movie:",
    df["title"].tolist()
)

# Recommend button
if st.button("Recommend Movies", use_container_width=True):

    recommendations = recommend_movies(selected_movie)

    st.subheader("🍿 Recommended Movies")

    # Display five recommendations
    for i, movie in enumerate(recommendations, start=1):
        st.success(f"{i}. {movie}")

st.divider()

st.caption(
    "Built using Python, Pandas, Scikit-learn "
    "and Streamlit | CODSOFT AI Internship"
)
