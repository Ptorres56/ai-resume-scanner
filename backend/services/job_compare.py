import re
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Ensure NLTK dependencies are available
nltk.download("punkt_tab", quiet=True)
nltk.download("averaged_perceptron_tagger_eng", quiet=True)


# ------------------------------------------------------
# BASIC CLEANING
# ------------------------------------------------------
def clean_text(text):
    """
    Light cleaning pass to improve NLP accuracy.
    We avoid aggressive cleaning so we don't lose important meaning.
    """
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# ------------------------------------------------------
# KEYWORD EXTRACTION (NOUNS + ADJECTIVES)
# ------------------------------------------------------
def extract_keywords(text):
    """
    Extracts meaningful keywords from text.
    We focus on nouns + adjectives because they tend to represent:
    - skills
    - tools
    - responsibilities
    - requirements
    """
    tokens = nltk.word_tokenize(text)
    pos_tags = nltk.pos_tag(tokens)

    keywords = [
        word for word, tag in pos_tags
        if (tag.startswith("NN") or tag.startswith("JJ"))
    ]

    keywords = [w.lower() for w in keywords if len(w) > 2 and w.isalpha()]
    return list(sorted(set(keywords)))


# ------------------------------------------------------
# BUCKETING: TECH / TOOLS / SOFT SKILLS / EXPERIENCE
# ------------------------------------------------------
def bucket_keywords(keywords):
    """
    Categorizes keywords into ATS-friendly buckets.
    Real ATS systems weigh categories differently.
    """

    buckets = {
        "technical": [],
        "tools": [],
        "soft_skills": [],
        "experience": []
    }

    TECH = {
        "python", "java", "javascript", "html", "css", "react",
        "sql", "backend", "frontend", "fullstack", "api",
        "algorithms", "data", "database", "nlp", "machine",
        "learning", "rest", "restful"
    }

    TOOLS = {
        "docker", "aws", "git", "github", "jira", "linux",
        "windows", "azure", "tensorflow", "pytorch",
        "node", "npm"
    }

    SOFT = {
        "communication", "teamwork", "collaboration", "adaptability",
        "problem", "solving", "leadership", "critical", "thinking"
    }

    EXP = {
        "debugging", "maintaining", "building", "designing",
        "deploying", "testing", "writing", "participating",
        "analyzing", "working"
    }

    for word in keywords:
        if word in TECH:
            buckets["technical"].append(word)
        elif word in TOOLS:
            buckets["tools"].append(word)
        elif word in SOFT:
            buckets["soft_skills"].append(word)
        elif word in EXP:
            buckets["experience"].append(word)

    return buckets


# ------------------------------------------------------
# WEIGHTED SCORING SYSTEM
# ------------------------------------------------------
def weighted_score(resume_buckets, job_buckets):
    """
    Weighted scoring simulates real ATS ranking logic.
    
    Technical skills and tools matter more than soft skills,
    and experience verbs show seniority and capability.
    """

    WEIGHTS = {
        "technical": 0.45,
        "tools": 0.20,
        "soft_skills": 0.15,
        "experience": 0.20,
    }

    scores = {}
    final_score = 0

    for bucket in WEIGHTS:
        job_words = set(job_buckets[bucket])
        resume_words = set(resume_buckets[bucket])

        if len(job_words) == 0:
            scores[bucket] = 100.0
            continue

        overlap = len(resume_words & job_words)
        coverage = overlap / len(job_words)

        bucket_score = round(coverage * 100, 2)
        scores[bucket] = bucket_score

        final_score += bucket_score * WEIGHTS[bucket]

    return round(final_score, 2), scores


# ------------------------------------------------------
# AI RECOMMENDATIONS ENGINE
# ------------------------------------------------------
def generate_recommendations(resume_buckets, job_buckets, missing, category_scores):
    """
    Creates human-like recommendations based on:
    - missing keywords
    - weak score categories
    - resume keyword distribution
    """

    recs = []

    # --- Low Technical Score ---
    if category_scores["technical"] < 60:
        recs.append(
            "Add more technical keywords that match the job, such as languages, APIs, or database terms."
        )

    # --- Missing Tools ---
    if len(missing["tools"]) > 0:
        recs.append(
            "Consider adding tool-related keywords like Git, Docker, AWS, or Linux if you have experience with them."
        )

    # --- Soft Skills Weakness ---
    if category_scores["soft_skills"] < 60:
        recs.append(
            "Strengthen your soft skills section by mentioning teamwork, problem solving, or communication experience."
        )

    # --- Experience Verbs Weak ---
    if category_scores["experience"] < 60:
        recs.append(
            "Add action verbs like designing, debugging, deploying, or testing to highlight hands-on experience."
        )

    # --- High-impact missing keywords ---
    for bucket, words in missing.items():
        if words:
            recs.append(
                f"Include missing {bucket.replace('_', ' ')} keywords: {', '.join(words[:5])}."
            )

    # Default message if resume is very strong
    if len(recs) == 0:
        recs.append("Your resume strongly matches this job description. Nice work!")

    return recs


# ------------------------------------------------------
# MAIN RESUME VS JOB COMPARISON PIPELINE
# ------------------------------------------------------
def compare_resume_to_job(resume_text, job_text):
    """
    Full ATS-style scoring pipeline.
    """

    # --- CLEAN TEXT ---
    resume_clean = clean_text(resume_text)
    job_clean = clean_text(job_text)

    # --- EXTRACT KEYWORDS ---
    resume_kw = extract_keywords(resume_clean)
    job_kw = extract_keywords(job_clean)

    # --- BUCKET KEYWORDS ---
    resume_buckets = bucket_keywords(resume_kw)
    job_buckets = bucket_keywords(job_kw)

    # --- WEIGHTED SCORE ---
    final_score, category_scores = weighted_score(resume_buckets, job_buckets)

    # --- MISSING PER BUCKET ---
    missing = {
        bucket: sorted(list(set(job_buckets[bucket]) - set(resume_buckets[bucket])))
        for bucket in job_buckets
    }

    # --- TF-IDF SIMILARITY ---
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([resume_clean, job_clean])
    tfidf_similarity = float(
        cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    )
    tfidf_similarity = round(tfidf_similarity * 100, 2)

    # --- AI RECOMMENDATIONS ---
    recommendations = generate_recommendations(
        resume_buckets, job_buckets, missing, category_scores
    )

    # --- FINAL DICT RETURNED TO FRONTEND ---
    return {
        "overall_score": final_score,
        "category_scores": category_scores,
        "tfidf_similarity": tfidf_similarity,
        "missing_keywords": missing,
        "resume_keywords": resume_kw,
        "recommendations": recommendations,
    }

