from sentence_transformers import SentenceTransformer, util

# Load model globally ONCE during server startup
model = SentenceTransformer('all-MiniLM-L6-v2')

def calculate_semantic_score(resume_text: str, job_text: str) -> float:
    if not resume_text or not job_text:
        return 0.0

    # Encode texts into 384-dimensional vectors
    embedding_resume = model.encode(resume_text, convert_to_tensor=True)
    embedding_job = model.encode(job_text, convert_to_tensor=True)

    # Compute cosine similarity
    similarity = util.cos_sim(embedding_resume, embedding_job)
    
    # Convert score to percentage
    score = float(similarity[0][0]) * 100
    return max(0.0, min(100.0, score))