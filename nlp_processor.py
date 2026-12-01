# ==========================================
# AI RESEARCH PAPER ASSISTANT
# File: nlp_processor.py
# ==========================================

import re


# 1. CLEAN TEXT
def clean_text(text):

    text = text.lower()

    text = re.sub(r"[^a-z0-9\s]", "", text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# 2. COUNT SENTENCES
def count_sentences(text):

    sentences = re.split(r"[.!?]+", text)

    sentences = [s.strip() for s in sentences if s.strip()]

    return len(sentences)


# 3. EXTRACT WORDS
def extract_words(text):

    cleaned_text = clean_text(text)

    words = cleaned_text.split()

    return words


# 4. FIND FREQUENT WORDS
def find_frequent_words(text, limit=10):

    words = extract_words(text)

    stop_words = {
        "the", "is", "are", "was", "were",
        "a", "an", "and", "or", "of",
        "in", "on", "to", "for", "with",
        "this", "that", "it", "as", "by"
    }

    filtered_words = [
        word for word in words
        if word not in stop_words
    ]

    frequency = {}

    for word in filtered_words:

        frequency[word] = frequency.get(word, 0) + 1

    sorted_words = sorted(
        frequency.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_words[:limit]


# 5. ANALYSE RESEARCH TEXT
def analyze_text(text):

    print("\n========== NLP TEXT ANALYSIS ==========")

    words = extract_words(text)

    sentences = count_sentences(text)

    print("Total Words:", len(words))

    print("Total Sentences:", sentences)

    print("Frequent Words:")

    frequent_words = find_frequent_words(text)

    if frequent_words:

        for word, count in frequent_words:

            print(f"{word}: {count}")

    else:

        print("No frequent words found.")

    print("=======================================")


# 6. ANALYSE ALL PAPER SECTIONS
def analyze_research_sections(sections):

    for section_name, content in sections.items():

        print(f"\n--- {section_name.upper()} ---")

        analyze_text(content)