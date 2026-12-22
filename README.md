Movie Recommendation System – Web Application

Project Overview

This project is a Machine Learning-based Movie Recommendation Web Application developed using Python, TF-IDF Vectorization, Cosine Similarity, and Gradio.

It recommends similar movies based on the movie title entered by the user.

Features

- Movie recommendations based on title.
- TF-IDF text vectorization.
- Cosine similarity-based recommendations.
- Handles valid movie titles.
- Handles invalid and empty inputs.
- Simple Gradio web interface.

Technologies Used

- Python
- Pandas
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Gradio
- Joblib

Project Structure

movie-recommendation-web-app/
├── app.py
├── requirements.txt
├── model_card.md
└── saved_model/
    ├── movies.pkl
    ├── tfidf.pkl
    └── tfidf_matrix.pkl

Installation

Install the required libraries:

pip install -r requirements.txt

Run the Application

python app.py

Model Details

The system uses TF-IDF vectorization to represent movie titles and genres. Cosine similarity is used to find movies with similar content.

See "Model Card" (model_card.md) for details about the model, evaluation, and limitations.

Testing

The application was tested with:

- Valid movie names
- Invalid movie names
- Empty inputs

Project Information

Task: Task 5 – Deploy Your Model as a Web App

Project: Movie Recommendation System
