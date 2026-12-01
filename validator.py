# ==========================================
# AI RESEARCH PAPER ASSISTANT
# File: validator.py
# ==========================================


# 1. CHECK WHETHER INPUT IS EMPTY
def validate_input(value, field_name):

    while not value.strip():

        print(f"Error: {field_name} cannot be empty.")

        value = input(f"Enter {field_name} again: ")

    return value.strip()


# 2. VALIDATE YEAR
def validate_year(year):

    while not year.isdigit() or len(year) != 4:

        print("Error: Enter a valid 4-digit year.")

        year = input("Enter year again: ")

    return year


# 3. VALIDATE ALL RESEARCH INPUTS
def validate_research_data(data):

    validated_data = {}

    for key, value in data.items():

        if isinstance(value, str):

            validated_data[key] = validate_input(
                value, key
            )

        else:

            validated_data[key] = value

    return validated_data


# 4. CHECK REFERENCE DETAILS
def validate_reference(author, year, title, journal):

    author = validate_input(author, "Reference Author")
    year = validate_year(year)
    title = validate_input(title, "Reference Title")
    journal = validate_input(journal, "Journal")

    return author, year, title, journal