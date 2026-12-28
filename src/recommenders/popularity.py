
import sys
from pathlib import Path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.data.load_data import Loader

class PopularityRecommender:
    def __init__(self,top_k=10):
        self.top_k = top_k



#movie file columns    
movie_columns = [
        "movie_id",
        "title",
        "release_date",
        "video_release_date",
        "imdb_url",
        "unknown",
        "Action",
        "Adventure",
        "Animation",
        "Children",
        "Comedy",
        "Crime",
        "Documentary",
        "Drama",
        "Fantasy",
        "Film_Noir",
        "Horror",
        "Musical",
        "Mystery",
        "Romance",
        "Sci_Fi",
        "Thriller",
        "War",
        "Western"
    ]



load_rating_data=Loader(r"D:\intelligent-recommendation-engine\data\raw\ml-100k\u.data")

#u.data file 
main_data = load_rating_data.load_data(
    ["user_id", "movie_id", "rating", "timestamp"]
)



#u.item
load_movie_data=Loader(r"D:\intelligent-recommendation-engine\data\raw\ml-100k\u.item")

movie_data=load_movie_data.load_data(movie_columns,separator="|",encoding="latin-1")

print(main_data.shape)
print(movie_data.shape)

print(main_data.head())
print(movie_data.head())