
import sys
from pathlib import Path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.data.load_data import Loader
import pandas as pd

class PopularityRecommender:
    def __init__(self, rating_path, movie_path, top_k=10):
        if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k <= 0:
            raise ValueError("top_k must be a positive integer.")
    
        self.top_k = top_k
        self.rating_data, self.movie_data = self.load_data(rating_path, movie_path)

    def load_data(self, rating_path, movie_path):
        rating_data = Loader(rating_path).load_data(
            ["user_id", "movie_id", "rating", "timestamp"]
        )
        movie_data = Loader(movie_path).load_data(
            movie_columns, separator="|", encoding="latin-1"
        )

        if rating_data is None:
            raise RuntimeError(f"Could not load rating data from {rating_path}.")
        if movie_data is None:
            raise RuntimeError(f"Could not load movie data from {movie_path}.")

        return rating_data, movie_data

    def cal_movie_stats(self,rating_data):
        movie_stats=rating_data.groupby("movie_id").agg(
            rating_count=("rating","count"),
            avg_rating=("rating","mean")
        )
        return movie_stats.reset_index()
    def cal_weighted_rating(self,rating_data,movie_stats):
        #overall rating data mean

        self.overall_rating = rating_data['rating'].mean()
        #caculates the threshold
        self.m= movie_stats['rating_count'].quantile(0.70)
        #takes only the data more than the threshold
        popular_movie = movie_stats[movie_stats["rating_count"]>=self.m].copy()
        #WR = (v/v+m)R+(m/v+m)C
        popular_movie['weighted_rating'] = (
                                                (popular_movie['rating_count'] /
                                                    (popular_movie['rating_count'] + self.m))
                                                    * popular_movie['avg_rating']
                                                    +
                                                    (self.m / (popular_movie['rating_count'] + self.m))
                                                    * self.overall_rating)
        sorted_popular_movie=popular_movie.sort_values(by="weighted_rating",ascending=False)
        return sorted_popular_movie

    def recommend(self):
        movie_stats = self.cal_movie_stats(self.rating_data)
        sorted_popular_movie = self.cal_weighted_rating(self.rating_data, movie_stats)

        self.sorted_popular_movie =pd.merge(
                                            sorted_popular_movie,self.movie_data[["movie_id","title"]],

                                            on ="movie_id",

                                            how="left"
        )
        
        self.sorted_popular_movie["title"] = (
        self.sorted_popular_movie["title"].fillna("Unknown Movie")
        )
        return self.sorted_popular_movie.head(self.top_k)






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



if __name__ == "__main__":
    rating_path = project_root / "data" / "raw" / "ml-100k" / "u.data"
    movie_path = project_root / "data" / "raw" / "ml-100k" / "u.item"

    recommender = PopularityRecommender(rating_path, movie_path)
    print(recommender.recommend())
