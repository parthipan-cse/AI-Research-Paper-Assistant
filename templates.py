# ==========================================
# AI RESEARCH PAPER ASSISTANT
# File: templates.py
# ==========================================


# 1. ABSTRACT GENERATOR
def generate_abstract(topic, objective, problem, methodology, findings):
    return f"""
ABSTRACT

Topic: {topic}

This research focuses on {topic}.

The main problem addressed in this study is {problem}.

The objective of this research is {objective}.

The methodology used in this research is {methodology}.

The findings indicate that {findings}.
"""


# 2. INTRODUCTION GENERATOR
def generate_introduction(topic, problem, objective):
    return f"""
INTRODUCTION

{topic} is an important area of research.

Problem Statement:
{problem}

Research Objective:
{objective}

This research aims to explore the topic and understand its
importance, challenges, and possible applications.
"""


# 3. LITERATURE REVIEW GENERATOR
def generate_literature_review(topic, previous_research):
    return f"""
LITERATURE REVIEW

This section examines previous research related to {topic}.

Previous Research:
{previous_research}

The information provided above can help identify existing
knowledge, research gaps, and opportunities for further study.
"""


# 4. METHODOLOGY GENERATOR
def generate_methodology(methodology):
    return f"""
METHODOLOGY

The following methodology was provided for this research:

{methodology}

This section describes the approach used to conduct the study.
"""


# 5. RESULTS GENERATOR
def generate_results(findings):
    return f"""
RESULTS

The findings provided for this research are:

{findings}

These findings are presented for further analysis.
"""


# 6. DISCUSSION GENERATOR
def generate_discussion(findings, objective):
    return f"""
DISCUSSION

The objective of this research was:

{objective}

The reported findings are:

{findings}

These findings should be evaluated in relation to the
research objective and the evidence collected.
"""


# 7. CONCLUSION GENERATOR
def generate_conclusion(topic, findings, objective):
    return f"""
CONCLUSION

This research explored {topic}.

The main objective was {objective}.

Based on the findings provided:

{findings}

Further research may help investigate this topic in greater depth.
"""


# ==========================================
# CITATION GENERATORS
# ==========================================


# 8. APA CITATION
def generate_apa_citation(author, year, title, journal):
    return (
        f"{author} ({year}). {title}. "
        f"{journal}."
    )


# 9. MLA CITATION
def generate_mla_citation(author, title, journal, year):
    return (
        f'{author}. "{title}." '
        f"{journal}, {year}."
    )


# 10. IEEE CITATION
def generate_ieee_citation(author, title, journal, year):
    return (
        f'{author}, "{title}," '
        f"{journal}, {year}."
    )


# ==========================================
# COMPLETENESS SCORE
# ==========================================

def calculate_quality_score(sections):
    total_sections = len(sections)

    if total_sections == 0:
        return 0

    completed_sections = 0

    for section in sections.values():
        if section.strip():
            completed_sections += 1

    score = (completed_sections / total_sections) * 100

    return round(score, 2)