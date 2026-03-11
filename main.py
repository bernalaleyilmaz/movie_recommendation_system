import pandas as pd
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import tkinter as tk
from tkinter import simpledialog, messagebox

print("Data is loading pls wait a few seconds !!!!!")


url = "https://raw.githubusercontent.com/YBI-Foundation/Dataset/main/Movies%20Recommendation.csv"
movies = pd.read_csv(url)

selected_features = ['Movie_Genre', 'Movie_Keywords', 'Movie_Tagline', 'Movie_Cast', 'Movie_Director']
for ft in selected_features:
    movies[ft] = movies[ft].fillna('')

combined_text = movies['Movie_Genre'] + ' ' + movies['Movie_Keywords'] + ' ' + movies['Movie_Tagline'] + ' ' + \
                       movies['Movie_Cast'] + ' ' + movies['Movie_Director']

vektor = TfidfVectorizer()
ozellik_vektor = vektor.fit_transform(combined_text)
similarity_scoree = cosine_similarity(ozellik_vektor)



def suggestmovie(aranan_film):
    allfilm_name = movies['Movie_Title'].tolist()
    similar_matches = difflib.get_close_matches(aranan_film, allfilm_name)

    if not similar_matches:
        return "I couldnt find that film! pls retry it pls"

    closest_matches = similar_matches[0]
    film_indexi = movies[movies.Movie_Title == closest_matches].index[0]
    similarity_list = list(enumerate(similarity_scoree[film_indexi]))
    sorted_movies = sorted(similarity_list, key=lambda x: x[1], reverse=True)


    final_txt = f"match in the system: '{closest_matches}' \n "
    final_txt += "-" * 30 + " \n "
    final_txt += "5 suggestion for people who like this film: \n \n "

    for i, film in enumerate(sorted_movies[1:6], 1):
        index = film[0]
        suggestedmovie_name = movies[movies.index == index]['Movie_Title'].values[0]
        final_txt += f"{i}. {suggestedmovie_name} \n"

    return final_txt



main_window = tk.Tk()
main_window.withdraw()


user_film = simpledialog.askstring("suggestion movie system", "whats your favorite movie?")


if user_film:

    oneriler = suggestmovie(user_film)


    messagebox.showinfo("Suggestion for you", oneriler)

print("process finished!")