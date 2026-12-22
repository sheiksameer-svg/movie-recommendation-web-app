Model Card – Movie Recommendation System

1. Model Purpose

This application recommends movies similar to a movie title entered by the user.

2. Dataset

The model uses the MovieLens movie dataset containing movie titles and genres.

3. Model Architecture

- TF-IDF Vectorization
- Cosine Similarity
- Python
- Scikit-learn
- Gradio

4. How It Works

1. The user enters a movie title.
2. The system searches for the matching movie.
3. TF-IDF features are used to represent movie information.
4. Cosine similarity identifies similar movies.
5. The application displays the top 5 recommendations.

5. Evaluation

The application was tested using:

- Valid movie titles
- Invalid movie titles
- Empty inputs

No formal accuracy score is reported because this is a content-based recommendation system without labelled evaluation data.

6. Limitations

- Recommendations depend on available movie titles and genres.
- New movies may not be included in the dataset.
- Similarity does not guarantee user preference.

7. Deployment

The application is built using Gradio and can be launched as a web application.

8. Author

Developed as part of Task 5 – Deploy Your Model as a Web App.
