import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

jobs = pd.read_csv("jobs.csv")

vectorizer = TfidfVectorizer()
job_vectors = vectorizer.fit_transform(jobs["skills"])

def recommend_jobs(user_skills):
    user_vec = vectorizer.transform([user_skills])
    similarity = cosine_similarity(user_vec, job_vectors).flatten()

    jobs["score"] = similarity
    top_jobs = jobs.sort_values(by="score", ascending=False).head(5)

    return top_jobs.to_dict(orient="records")