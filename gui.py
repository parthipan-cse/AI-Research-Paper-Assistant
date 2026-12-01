# ==========================================
# AI RESEARCH PAPER ASSISTANT
# Graphical User Interface
# ==========================================

import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText

from templates import (
    generate_abstract,
    generate_introduction,
    generate_literature_review,
    generate_methodology,
    generate_results,
    generate_discussion,
    generate_conclusion
)

from storage import save_research_data, save_research_paper, load_research_data

from quality import calculate_quality_score, analyze_word_count

from nlp_processor import analyze_text

from citations import display_all_citations


# ==========================================
# SAMPLE DATA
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
            "author": "Enter verified author",
            "year": "2024",
            "title": "Enter verified research title",
            "journal": "Enter verified journal"
        }
    }


# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("AI Research Paper Assistant")

root.geometry("1050x750")

root.configure(bg="#f0f2f5")


# ==========================================
# TITLE
# ==========================================

title_label = tk.Label(
    root,
    text="AI RESEARCH PAPER ASSISTANT",
    font=("Arial", 20, "bold"),
    bg="#f0f2f5"
)

title_label.pack(pady=15)


# ==========================================
# INPUT FRAME
# ==========================================

input_frame = tk.Frame(root, bg="#f0f2f5")

input_frame.pack(pady=10)


fields = [
    "author",
    "title",
    "topic",
    "objective",
    "problem",
    "methodology",
    "findings",
    "previous_research",
    "reference_author",
    "reference_year",
    "reference_title",
    "reference_journal"
]


labels = [
    "Author Name",
    "Research Paper Title",
    "Research Topic",
    "Research Objective",
    "Research Problem",
    "Methodology",
    "Research Findings",
    "Previous Research",
    "Reference Author",
    "Publication Year",
    "Reference Title",
    "Journal Name"
]


entries = {}


for index, field in enumerate(fields):

    row = index // 2
    column = (index % 2) * 2

    label = tk.Label(
        input_frame,
        text=labels[index],
        bg="#f0f2f5",
        font=("Arial", 10)
    )

    label.grid(
        row=row,
        column=column,
        padx=8,
        pady=6,
        sticky="w"
    )

    entry = tk.Entry(
        input_frame,
        width=32,
        font=("Arial", 10)
    )

    entry.grid(
        row=row,
        column=column + 1,
        padx=8,
        pady=6
    )

    entries[field] = entry


# ==========================================
# GET INPUT DATA
# ==========================================

def get_data():

    for field, entry in entries.items():

        if not entry.get().strip():

            messagebox.showwarning(
                "Missing Information",
                f"Please enter {field.replace('_', ' ')}."
            )

            return None

    return {
        "author": entries["author"].get().strip(),
        "title": entries["title"].get().strip(),
        "topic": entries["topic"].get().strip(),
        "objective": entries["objective"].get().strip(),
        "problem": entries["problem"].get().strip(),
        "methodology": entries["methodology"].get().strip(),
        "findings": entries["findings"].get().strip(),
        "previous_research": entries["previous_research"].get().strip(),

        "reference": {
            "author": entries["reference_author"].get().strip(),
            "year": entries["reference_year"].get().strip(),
            "title": entries["reference_title"].get().strip(),
            "journal": entries["reference_journal"].get().strip()
        }
    }


# ==========================================
# FILL SAMPLE DATA
# ==========================================

def fill_sample():

    data = get_sample_data()

    for field in entries:
        entries[field].delete(0, tk.END)

    for field in fields:

        if field.startswith("reference_"):

            key = field.replace("reference_", "")

            value = data["reference"][key]

        else:

            value = data[field]

        entries[field].insert(0, value)


# ==========================================
# GENERATE PAPER
# ==========================================

def generate_paper():

    data = get_data()

    if data is None:
        return

    ref = data["reference"]

    if not ref["year"].isdigit() or len(ref["year"]) != 4:

        messagebox.showwarning(
            "Invalid Year",
            "Enter a valid four-digit publication year."
        )

        return

    try:

        abstract = generate_abstract(
            data["topic"],
            data["objective"],
            data["problem"],
            data["methodology"],
            data["findings"]
        )

        introduction = generate_introduction(
            data["topic"],
            data["problem"],
            data["objective"]
        )

        literature = generate_literature_review(
            data["topic"],
            data["previous_research"]
        )

        methodology = generate_methodology(
            data["methodology"]
        )

        results = generate_results(
            data["findings"]
        )

        discussion = generate_discussion(
            data["findings"],
            data["objective"]
        )

        conclusion = generate_conclusion(
            data["topic"],
            data["findings"],
            data["objective"]
        )

        sections = {
            "Abstract": abstract,
            "Introduction": introduction,
            "Literature Review": literature,
            "Methodology": methodology,
            "Results": results,
            "Discussion": discussion,
            "Conclusion": conclusion
        }

        paper = f"""
AI RESEARCH PAPER ASSISTANT

Title: {data['title']}
Author: {data['author']}

{abstract}

{introduction}

{literature}

{methodology}

{results}

{discussion}

{conclusion}

REFERENCES

{ref['author']} ({ref['year']}). {ref['title']}. {ref['journal']}.
"""

        # Display paper

        output_box.delete("1.0", tk.END)

        output_box.insert(tk.END, paper)

        # Save files

        save_research_data(data)

        save_research_paper(paper)

        # Quality report

        score = calculate_quality_score(sections)

        words = analyze_word_count(sections)

        status_label.config(
            text=f"Completeness: {score}% | Total Words: {words}"
        )

        messagebox.showinfo(
            "Success",
            "Research paper generated and saved successfully!"
        )

    except Exception as error:

        messagebox.showerror(
            "Error",
            str(error)
        )


# ==========================================
# LOAD PREVIOUS DATA
# ==========================================

def load_previous():

    data = load_research_data()

    if data is None:
        return

    try:

        for field in fields:

            if field.startswith("reference_"):

                key = field.replace("reference_", "")

                value = data["reference"][key]

            else:

                value = data[field]

            entries[field].delete(0, tk.END)

            entries[field].insert(0, value)

        messagebox.showinfo(
            "Success",
            "Previous research loaded successfully!"
        )

    except (KeyError, TypeError):

        messagebox.showerror(
            "Error",
            "The saved research file has an invalid structure."
        )


# ==========================================
# ANALYSE PAPER
# ==========================================

def analyse_paper():

    paper = output_box.get("1.0", tk.END).strip()

    if not paper:

        messagebox.showwarning(
            "Warning",
            "Generate a paper first."
        )

        return

    analyze_text(paper)

    messagebox.showinfo(
        "Analysis",
        "NLP analysis completed. Check the VS Code terminal."
    )


# ==========================================
# BUTTON FRAME
# ==========================================

button_frame = tk.Frame(root, bg="#f0f2f5")

button_frame.pack(pady=12)


tk.Button(
    button_frame,
    text="Fill Sample Data",
    command=fill_sample,
    width=17
).grid(row=0, column=0, padx=5)


tk.Button(
    button_frame,
    text="Generate Paper",
    command=generate_paper,
    width=17
).grid(row=0, column=1, padx=5)


tk.Button(
    button_frame,
    text="Load Previous",
    command=load_previous,
    width=17
).grid(row=0, column=2, padx=5)


tk.Button(
    button_frame,
    text="Analyse Paper",
    command=analyse_paper,
    width=17
).grid(row=0, column=3, padx=5)


# ==========================================
# STATUS LABEL
# ==========================================

status_label = tk.Label(
    root,
    text="Completeness: Not calculated",
    font=("Arial", 11, "bold"),
    bg="#f0f2f5"
)

status_label.pack(pady=8)


# ==========================================
# OUTPUT AREA
# ==========================================

output_label = tk.Label(
    root,
    text="GENERATED RESEARCH PAPER",
    font=("Arial", 12, "bold"),
    bg="#f0f2f5"
)

output_label.pack(pady=5)


output_box = ScrolledText(
    root,
    width=115,
    height=15,
    font=("Consolas", 10)
)

output_box.pack(padx=15, pady=10)


# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()