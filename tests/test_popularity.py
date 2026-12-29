import sys
from pathlib import Path
project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root))
import pandas as pd

from src.recommenders.popularity import PopularityRecommender


def test_cal_movie_stats():

    rating_data = pd.DataFrame({
        "user_id": [1, 2, 3, 1, 2],
        "movie_id": [10, 10, 10, 20, 20],
        "rating": [5, 4, 3, 4, 5],
        "timestamp": [100, 200, 300, 400, 500]
    })

    recommender = PopularityRecommender.__new__(
        PopularityRecommender
    )

    result = recommender.cal_movie_stats(rating_data)

    assert result.loc[result["movie_id"] == 10, "rating_count"].iloc[0] == 3

    assert result.loc[result["movie_id"] == 10, "avg_rating"].iloc[0] == 4

    assert result.loc[result["movie_id"] == 20, "rating_count"].iloc[0] == 2

    assert result.loc[result["movie_id"] == 20, "avg_rating"].iloc[0] == 4.5

def test_cal_weighted_rating():

    rating_data = pd.DataFrame({
        "user_id": [1, 2, 3, 4, 5, 6],
        "movie_id": [10, 10, 10, 20, 20, 30],
        "rating": [5, 4, 5, 3, 4, 2],
        "timestamp": [100, 200, 300, 400, 500, 600]
    })

    movie_stats = pd.DataFrame({
        "movie_id": [10, 20, 30],
        "rating_count": [3, 2, 1],
        "avg_rating": [14/3, 3.5, 2.0]
    })

    recommender = PopularityRecommender.__new__(
        PopularityRecommender
    )

    result = recommender.cal_weighted_rating(
        rating_data, movie_stats
    )

    assert recommender.overall_rating == rating_data["rating"].mean()

    assert recommender.m == movie_stats["rating_count"].quantile(0.70)

    assert (result["rating_count"] >= recommender.m).all()

    assert result["weighted_rating"].is_monotonic_decreasing

def test_recommend_returns_top_k():

    rating_data = pd.DataFrame({
        "user_id": range(1, 56),
        "movie_id": (
        [10] * 10 +
        [20] * 9 +
        [30] * 8 +
        [40] * 7 +
        [50] * 6 +
        [60] * 5 +
        [70] * 4 +
        [80] * 3 +
        [90] * 2 +
        [100] * 1
        ),
        "rating": [4, 5, 4, 5, 3] * 11,
        "timestamp": range(100, 5600, 100)
    })

    movie_data = pd.DataFrame({
        "movie_id": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
        "title": [
        "Movie A", "Movie B", "Movie C", "Movie D",
        "Movie E", "Movie F", "Movie G", "Movie H",
        "Movie I", "Movie J"
        ]
    })

    recommender = PopularityRecommender.__new__(
        PopularityRecommender
    )

    recommender.rating_data = rating_data
    recommender.movie_data = movie_data
    recommender.top_k = 2

    result = recommender.recommend()

    assert len(result) == 2
    assert result["movie_id"].nunique() == 2
    assert "title" in result.columns
    assert result["weighted_rating"].is_monotonic_decreasing
    assert result["title"].notna().all()

def test_recommend_when_movies_are_insufficient():

    rating_data = pd.DataFrame({
        "user_id": range(1, 56),
        "movie_id": (
            [10] * 10 +
            [20] * 9 +
            [30] * 8 +
            [40] * 7 +
            [50] * 6 +
            [60] * 5 +
            [70] * 4 +
            [80] * 3 +
            [90] * 2 +
            [100] * 1
        ),
        "rating": [4, 5, 4, 5, 3] * 11,
        "timestamp": range(100, 5600, 100)
    })

    movie_data = pd.DataFrame({
        "movie_id": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
        "title": [f"Movie {i}" for i in range(10)]
    })

    recommender = PopularityRecommender.__new__(
        PopularityRecommender
    )

    recommender.rating_data = rating_data
    recommender.movie_data = movie_data
    recommender.top_k = 10

    result = recommender.recommend()

    assert len(result) < recommender.top_k
    assert len(result) > 0
    assert result["movie_id"].nunique() == len(result)

def test_recommend_with_missing_movie_metadata():

    rating_data = pd.DataFrame({
        "user_id": range(1, 56),
        "movie_id": (
            [10] * 10 +
            [20] * 9 +
            [30] * 8 +
            [40] * 7 +
            [50] * 6 +
            [60] * 5 +
            [70] * 4 +
            [80] * 3 +
            [90] * 2 +
            [100] * 1
        ),
        "rating": [4, 5, 4, 5, 3] * 11,
        "timestamp": range(100, 5600, 100)
    })

    movie_data = pd.DataFrame({
        "movie_id": [10, 20],
        "title": ["Movie A", "Movie B"]
    })

    recommender = PopularityRecommender.__new__(
        PopularityRecommender
    )

    recommender.rating_data = rating_data
    recommender.movie_data = movie_data
    recommender.top_k = 3

    result = recommender.recommend()

    assert len(result) == 3
    assert result["title"].notna().all()
    assert "Unknown Movie" in result["title"].values