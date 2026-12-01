import json

from templates import (
    generate_abstract,
    generate_introduction,
    generate_literature_review,
    generate_methodology,
    generate_results,
    generate_discussion,
    generate_conclusion
)

from citations import display_all_citations

from validator import validate_input, validate_year

from storage import (
    save_research_data,
    save_research_paper,
    load_research_data
)

from quality import display_quality_report

from nlp_processor import analyze_text


# ==========================================
# SAMPLE RESEARCH DATA
# ==========================================

def get_sample_data():

    return {
        "author": "Student",
        "title": "Applications of Artificial Intelligence in Healthcare",
        "topic": "Artificial Intelligence in Healthcare",
        "objective": "To study how AI can support medical diagnosis",
        "problem": "Delays in diagnosis and limited access to healthcare services",
        "methodology": "Literature-based research using published studies",
        "findings": "AI tools may support medical professionals in analysing information",
        "previous_research": "Previous studies have explored machine learning in disease detection and medical image analysis",
        "reference": {
            "author": "Enter a verified author",
            "year": "2024",
            "title": "Enter a verified research paper title",
            "journal": "Enter a verified journal name"
        }
    }


# ==========================================
# COLLECT MANUAL INPUT
# ==========================================

def get_manual_data():

    print("\nEnter Research Information")

    data = {
        "author": validate_input(input("Author: "), "Author"),
        "title": validate_input(input("Paper Title: "), "Title"),
        "topic": validate_input(input("Topic: "), "Topic"),
        "objective": validate_input(input("Objective: "), "Objective"),
        "problem": validate_input(input("Problem: "), "Problem"),
        "methodology": validate_input(input("Methodology: "), "Methodology"),
        "findings": validate_input(input("Findings: "), "Findings"),
        "previous_research": validate_input(input("Previous Research: "), "Previous Research")
    }

    print("\nEnter Reference Information")

    data["reference"] = {
        "author": validate_input(input("Reference Author: "), "Reference Author"),
        "year": validate_year(input("Publication Year: ")),
        "title": validate_input(input("Reference Title: "), "Reference Title"),
        "journal": validate_input(input("Journal Name: "), "Journal Name")
    }

    return data


# ==========================================
# GENERATE RESEARCH PAPER
# ==========================================

def generate_paper(data):

    author = data["author"]
    title = data["title"]
    topic = data["topic"]
    objective = data["objective"]
    problem = data["problem"]
    methodology = data["methodology"]
    findings = data["findings"]
    previous_research = data["previous_research"]

    reference = data["reference"]

    abstract = generate_abstract(
        topic, objective, problem, methodology, findings
    )

    introduction = generate_introduction(
        topic, problem, objective
    )

    literature_review = generate_literature_review(
        topic, previous_research
    )

    methodology_section = generate_methodology(methodology)

    results = generate_results(findings)

    discussion = generate_discussion(findings, objective)

    conclusion = generate_conclusion(
        topic, findings, objective
    )

    sections = {
        "Abstract": abstract,
        "Introduction": introduction,
        "Literature Review": literature_review,
        "Methodology": methodology_section,
        "Results": results,
        "Discussion": discussion,
        "Conclusion": conclusion
    }

    research_paper = f"""
AI RESEARCH PAPER ASSISTANT

Title: {title}
Author: {author}

{abstract}

{introduction}

{literature_review}

{methodology_section}

{results}

{discussion}

{conclusion}

REFERENCES

"""

    research_paper += (
        f"{reference['author']} "
        f"({reference['year']}). "
        f"{reference['title']}. "
        f"{reference['journal']}."
    )

    print("\n========== GENERATED PAPER ==========")
    print(research_paper)

    save_research_data(data)
    save_research_paper(research_paper)

    display_quality_report(sections)

    analyze_text(research_paper)

    display_all_citations(
        reference["author"],
        reference["year"],
        reference["title"],
        reference["journal"]
    )


# ==========================================
# MAIN MENU
# ==========================================

def main():

    while True:

        print("\n================================")
        print(" AI RESEARCH PAPER ASSISTANT")
        print("================================")

        print("1. Generate Using Sample Data")
        print("2. Enter My Own Research")
        print("3. Load Previous Research")
        print("4. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":

            print("\nLoading Sample Data...")

            data = get_sample_data()

            generate_paper(data)

        elif choice == "2":

            data = get_manual_data()

            generate_paper(data)

        elif choice == "3":

            data = load_research_data()

            if data is not None:

                generate_paper(data)

        elif choice == "4":

            print("\nThank you for using the Research Assistant!")

            break

        else:

            print("\nInvalid choice. Enter 1, 2, 3 or 4.")


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    main()