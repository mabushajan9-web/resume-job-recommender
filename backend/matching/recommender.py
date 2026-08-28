def recommend_jobs(jobs,scores,top_n=10):
    recommendations=[]

    for job, score in zip(jobs,scores):
        recommendations.append({
            "title":job["title"],
            "company":job["company"],
            "location":job["location"],
            "description":job["description"],
            "url":job["url"],
            "match_score":round(float(score)*100,2)
        })

    recommendations.sort(
        key=lambda x:x["match_score"],reverse=True
    )
    return recommendations[:top_n]