# ==========================================
# AI RESEARCH PAPER ASSISTANT
# File: citations.py
# ==========================================


# 1. APA CITATION
def generate_apa_citation(author, year, title, journal):

    citation = (
        f"{author} ({year}). {title}. {journal}."
    )

    return citation


# 2. MLA CITATION
def generate_mla_citation(author, title, journal, year):

    citation = (
        f'{author}. "{title}." {journal}, {year}.'
    )

    return citation


# 3. IEEE CITATION
def generate_ieee_citation(author, title, journal, year):

    citation = (
        f'{author}, "{title}," {journal}, {year}.'
    )

    return citation


# 4. DISPLAY ALL CITATION FORMATS
def display_all_citations(author, year, title, journal):

    print("\n========== CITATION FORMATS ==========")

    print("\nAPA Format:")
    print(generate_apa_citation(author, year, title, journal))

    print("\nMLA Format:")
    print(generate_mla_citation(author, title, journal, year))

    print("\nIEEE Format:")
    print(generate_ieee_citation(author, title, journal, year))