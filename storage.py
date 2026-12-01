import json


# 1. SAVE RESEARCH DATA AS JSON
def save_research_data(data, filename="research_data.json"):

    try:
        with open(filename, "w", encoding="utf-8") as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nResearch data saved successfully!")
        print("File:", filename)

    except (OSError, TypeError) as error:

        print("Error saving research data:", error)


# 2. LOAD RESEARCH DATA FROM JSON
def load_research_data(filename="research_data.json"):

    try:
        with open(filename, "r", encoding="utf-8") as file:

            data = json.load(file)

        print("\nResearch data loaded successfully!")

        return data

    except FileNotFoundError:

        print("Error: Research data file not found.")
        return None

    except (json.JSONDecodeError, OSError) as error:

        print("Error loading research data:", error)
        return None


# 3. SAVE RESEARCH PAPER AS TXT
def save_research_paper(paper, filename="research_paper.txt"):

    try:
        with open(filename, "w", encoding="utf-8") as file:

            file.write(paper)

        print("\nResearch paper saved successfully!")
        print("File:", filename)

    except OSError as error:

        print("Error saving research paper:", error)