from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume_vector, job_vectors):
    scores=cosine_similarity(resume_vector,job_vectors)
    return scores[0]