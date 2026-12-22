import gradio as gr
import pandas as pd
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "saved_model")

movies = joblib.load(os.path.join(MODEL_DIR, "movies.pkl"))
tfidf = joblib.load(os.path.join(MODEL_DIR, "tfidf.pkl"))
tfidf_matrix = joblib.load(
    os.path.join(MODEL_DIR, "tfidf_matrix.pkl")
)

from sklearn.metrics.pairwise import cosine_similarity

similarity = cosine_similarity(tfidf_matrix)

def recommend_movies(movie_name, top_n=5):
    if not movie_name or not movie_name.strip():
        return "Please enter a movie name."

    matches = movies[
        movies["title"].str.contains(
            movie_name.strip(),
            case=False,
            na=False
        )
    ]

    if matches.empty:
        return "Movie not found. Please try another title."

    movie_index = matches.index[0]

    scores = list(enumerate(similarity[movie_index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = [
        movies.iloc[index]["title"]
        for index, score in scores[1:top_n+1]
    ]

    return "\n".join(
        [f"{i+1}. {name}" for i, name in enumerate(recommendations)]
    )

demo = gr.Interface(
    fn=recommend_movies,
    inputs=gr.Textbox(
        label="Enter Movie Name",
        placeholder="Enter a movie title"
    ),
    outputs=gr.Textbox(label="Recommended Movies"),
    title="Movie Recommendation System",
    description="Discover similar movies using Machine Learning."
)

if __name__ == "__main__":
    demo.launch()

