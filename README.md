# Exploratory Data Analysis (EDA) Summary

Exploratory Data Analysis was performed on the MovieLens 100K dataset to understand user rating patterns, user activity, movie popularity, long-tail distribution, matrix sparsity, and popularity bias.

### 1. Rating Distribution

- The dataset contains 100,000 ratings.
- Rating 4 was the most frequently given rating, with 34,174 ratings.
- Rating 3 received 27,145 ratings.
- Rating 5 received 21,201 ratings.
- The average rating was approximately 3.53, and the median was 4.

**Observation:** Users generally gave ratings towards the higher end of the rating scale.

### 2. User Activity Distribution

- Total users: 943.
- Average ratings per user: approximately 106.
- Median ratings per user: 65.
- Minimum ratings by a user: 20.
- Maximum ratings by a user: 737.

**Observation:** User activity is unevenly distributed. Some users provide significantly more ratings than others.

### 3. Movie Popularity Distribution

- Total movies with ratings: 1,682.
- Average ratings per movie: approximately 59.45.
- Median ratings per movie: 27.
- Minimum ratings received by a movie: 1.
- Maximum ratings received by a movie: 583.

**Observation:** Movie popularity varies considerably. Some movies receive many ratings, while others receive very few.

### 4. Long-Tail Phenomenon

- A small number of movies receive a large number of ratings.
- Many movies receive relatively few ratings.
- The average rating count among the top 20% of popular movies was approximately 192.32.
- The remaining 80% of movies had an average of approximately 26.29 ratings.

**Observation:** Movie popularity follows a long-tail distribution, where a small group of movies dominates user interactions.

### 5. Matrix Sparsity

- Total users: 943.
- Total movies: 1,682.
- Possible user-movie combinations: 1,586,126.
- Actual ratings: 100,000.
- Matrix density: approximately 6.30%.
- Matrix sparsity: approximately 93.70%.

**Observation:** Most possible user-movie combinations do not contain ratings. This creates challenges for collaborative filtering recommendation algorithms.

### 6. Popularity Bias

- The most popular movie was movie ID 50, with 583 ratings and an average rating of approximately 4.36.
- Movie ID 258 received 509 ratings with an average rating of approximately 3.80.
- Movie ID 294 received 485 ratings with an average rating of approximately 3.16.
- Several highest-rated movies had an average rating of 5.0 but received only 1–3 ratings.

**Observation:** Popularity and average rating are different measures. Highly rated movies are not necessarily popular, and popular movies are not necessarily highly rated. Recommendation systems should consider user preferences rather than relying only on popularity.

### Conclusion

EDA helped identify rating patterns, differences in user activity, movie popularity, long-tail distribution, matrix sparsity, and popularity bias.

These findings provide a foundation for developing recommendation algorithms, including popularity-based recommendations and collaborative filtering.