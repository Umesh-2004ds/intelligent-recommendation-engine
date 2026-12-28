
import sys
from pathlib import Path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.data.load_data import Loader

class PopularityRecommender:
    def __init__(self,top_k=10):
        self.top_k = top_k
        

    def load_data(self, columns,file_path, sep="\t", encoding="utf-8"):
        loader = Loader(file_path)
        self.data = loader.load_data(columns, sep, encoding)
        return self.data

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



recommender = PopularityRecommender()

#u.data file 
main_data = recommender.load_data(
    ["user_id", "movie_id", "rating", "timestamp"],
    file_path=r"D:\intelligent-recommendation-engine\data\raw\ml-100k\u.data"
)

print(main_data)
#u.item

movie_data=recommender.load_data(movie_columns,sep="|",encoding="latin-1",
                                 file_path=r"D:\intelligent-recommendation-engine\data\raw\ml-100k\u.item")

print(movie_data)