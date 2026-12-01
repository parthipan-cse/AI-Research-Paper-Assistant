# ==========================================
# AI RESEARCH PAPER ASSISTANT
# File: quality.py
# ==========================================


# 1. COUNT WORDS
def count_words(text):

    words = text.split()

    return len(words)


# 2. COUNT WORDS IN EACH SECTION
def analyze_word_count(sections):

    print("\n========== WORD COUNT ANALYSIS ==========")

    total_words = 0

    for section_name, content in sections.items():

        words = count_words(content)

        total_words += words

        print(f"{section_name}: {words} words")

    print("-----------------------------------------")
    print("Total Words:", total_words)

    return total_words


# 3. CALCULATE COMPLETENESS SCORE
def calculate_quality_score(sections):

    if not sections:
        return 0

    completed_sections = 0

    total_sections = len(sections)

    for content in sections.values():

        if content.strip():

            completed_sections += 1

    score = (completed_sections / total_sections) * 100

    return round(score, 2)


# 4. DISPLAY QUALITY REPORT
def display_quality_report(sections):

    print("\n========== QUALITY REPORT ==========")

    score = calculate_quality_score(sections)

    total_words = analyze_word_count(sections)

    print("\nCompleteness Score:", score, "%")

    if score == 100:
        print("Status: All sections contain text.")

    elif score >= 70:
        print("Status: Some sections need improvement.")

    else:
        print("Status: Several sections are incomplete.")

    print("Total Word Count:", total_words)

    print("====================================")