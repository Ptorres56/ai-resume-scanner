import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string

# Make sure the required NLTK data is available.
# If it's missing, we download it on the fly.
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

try:
    nltk.data.find("corpora/stopwords")
except LookupError:
    nltk.download("stopwords")


def extract_keywords(text):
    # Convert to lowercase for consistency
    text = text.lower()

    # Tokenize
    words = nltk.word_tokenize(text)

    # Define stopwords + add extra useless words
    stop_words = set(stopwords.words("english"))
    custom_stopwords = {
        "updated", "using", "various", "work", "worked", "working", "new",
        "one", "food", "foodstuffs", "meals", "poultry", "appliances",
        "kitchen", "cut", "prepared", "preparing", "served", "serving"
    }
    stop_words.update(custom_stopwords)

    # Filter out stopwords + punctuation + numbers
    cleaned_words = [
        w for w in words
        if w.isalpha() and w not in stop_words
    ]

    # TECH + SOFT SKILL VOCABULARY
    important_keywords = {
        # TECHNICAL SKILLS
        "python", "java", "javascript", "sql", "html", "css", "react",
        "flask", "apis", "api", "database", "databases", "docker",
        "git", "github", "node", "linux", "cloud", "aws",

        # SOFT SKILLS
        "communication", "teamwork", "leadership", "problem", "problems",
        "solving", "responsible", "adaptability", "reliable", "critical"
    }

    # Only keep words that appear in dictionary
    filtered_keywords = [
        w for w in cleaned_words if w in important_keywords
    ]

    # Return a clean unique list
    return sorted(list(set(filtered_keywords)))
