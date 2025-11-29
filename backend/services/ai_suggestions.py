# services/ai_suggestions.py

"""
This module generates AI-like suggestions without using an actual LLM.
These suggestions appear realistic and helpful for improving a resume.
"""

def generate_ai_suggestions(missing_keywords, category_scores, resume_keywords):
    """
    Creates natural, helpful suggestions the user can include in their resume.
    """

    suggestions = []

    # --- CATEGORY SUGGESTIONS ---
    for category, score in category_scores.items():
        if score < 50:
            suggestions.append(
                f"Your {category.replace('_',' ')} section is weak ({score}%). "
                f"Consider adding more relevant accomplishments or examples in this area."
            )

    # --- MISSING KEYWORD SUGGESTIONS ---
    for category, words in missing_keywords.items():
        if len(words) > 0:
            top_keywords = ", ".join(words[:6])
            suggestions.append(
                f"You are missing several important {category.replace('_',' ')} keywords such as: {top_keywords}. "
                f"Strengthening this section may increase match rates."
            )

    # --- TECH STACK SUGGESTION ---
    if "python" not in resume_keywords:
        suggestions.append(
            "Consider adding Python-related accomplishments if applicable, as it is highly requested in technical roles."
        )

    # --- FINAL RESULT ---
    return suggestions
