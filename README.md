# 🎬 Content-Based Movie Recommendation Engine

A machine learning-based movie recommendation system built with Python. This project utilizes Natural Language Processing (NLP) techniques to analyze movie metadata and suggest similar films based on user preferences.

It's a Content-Based Movie Recommendation System. You simply type in your favorite movie, and the program uses some math and natural language processing to suggest 5 similar movies you might enjoy!

## 🧠 What I Learned from This Project
Instead of just following a tutorial, I built this to understand how algorithms work behind the scenes. Through this project, I practically learned:
* **Data Preprocessing:** How to clean and handle a dataset of ~5000 movies using `Pandas`.
* **Text to Math (NLP):** How `TF-IDF Vectorization` turns movie genres, cast, and summaries into numerical vectors.
* **Algorithm Logic:** How to use `Cosine Similarity` to calculate the distance/similarity between different movies.
* **Error Handling:** Using `difflib` to catch user typos (because nobody spells movie names perfectly!).
* **Basic GUI:** Creating a simple popup interface with `Tkinter` so the code doesn't just run in a boring black terminal.

## 🛠️ Tech Stack
* **Language:** Python
* **Libraries:** Pandas, Scikit-learn (TF-IDF & Cosine Similarity)
* **Interface:** Tkinter


## ⚙️ How to Run
1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/bernalaleyilmaz/movie_recommendation_system.git](https://github.com/bernalaleyilmaz/movie_recommendation_system.git)