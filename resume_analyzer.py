import os
import re
from docx import Document

# RESUME ANALYZER
# Supports .txt and .docx files
 
# FUNCTION TO READ TXT FILE

def read_txt_file(filename):

    with open(
        filename,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()

# FUNCTION TO READ DOCX FILE

def read_docx_file(filename):

    document = Document(filename)

    text = []

    # Read normal paragraphs
    for paragraph in document.paragraphs:

        text.append(paragraph.text)

    # Read text from tables
    for table in document.tables:

        for row in table.rows:

            for cell in row.cells:

                text.append(cell.text)

    return "\n".join(text)


# FIND RESUME FILE

def find_resume():

    possible_files = [
        file
        for file in os.listdir(".")
        if file.lower().endswith((".txt", ".docx"))
    ]

    if len(possible_files) == 0:

        print()
        print("ERROR: No resume file found.")
        print()
        print(
            "Please put a .txt or .docx resume "
            "in the same folder as this program."
        )

        return None

    if len(possible_files) > 1:

        print()
        print("Multiple resume files found:")
        print()

        for number, file in enumerate(
            possible_files,
            start=1
        ):

            print(
                f"{number}. {file}"
            )

        print()

        choice = input(
            "Enter the number of the resume you want to analyze: "
        )

        try:

            choice = int(choice)

            if choice < 1 or choice > len(possible_files):

                print("Invalid choice.")

                return None

            return possible_files[choice - 1]

        except ValueError:

            print("Please enter a valid number.")

            return None

    return possible_files[0]

# READ RESUME

resume_file = find_resume()

if resume_file is None:

    exit()


print()
print("======================================")
print("        RESUME ANALYZER")
print("======================================")

print()

print(
    f"Selected resume: {resume_file}"
)

# EXTRACT TEXT
 
try:

    if resume_file.lower().endswith(".docx"):

        resume_text = read_docx_file(
            resume_file
        )

    elif resume_file.lower().endswith(".txt"):

        resume_text = read_txt_file(
            resume_file
        )

    else:

        print("Unsupported file type.")

        exit()

except Exception as error:

    print()
    print("Could not read the resume.")
    print("Error:", error)

    exit()


# Convert everything to lowercase
resume_text = resume_text.lower()

# CHECK WHETHER RESUME HAS TEXT

if not resume_text.strip():

    print()
    print("ERROR: Resume appears to be empty.")

    exit()
 
# GET JOB SKILLS

print()

print(
    "Enter the skills required for the job."
)

print(
    "Separate each skill using commas."
)

print()

job_input = input(
    "Required skills: "
)


# Convert input into a list
required_skills = [
    skill.strip().lower()
    for skill in job_input.split(",")
    if skill.strip()
]

# CHECK WHETHER SKILLS WERE ENTERED

if len(required_skills) == 0:

    print()
    print("No skills were entered.")

    exit()

# FIND MATCHED AND MISSING SKILLS

matched_skills = []

missing_skills = []


for skill in required_skills:

    # Create a safe search pattern
    pattern = r"\b" + re.escape(skill) + r"\b"

    if re.search(
        pattern,
        resume_text
    ):

        matched_skills.append(skill)

    else:

        missing_skills.append(skill)

# CALCULATE MATCH SCORE

score = (
    len(matched_skills)
    /
    len(required_skills)
) * 100


# DISPLAY RESULT

print()

print("======================================")
print("          ANALYSIS RESULT")
print("======================================")

print()

print(
    f"Resume Match Score: {score:.2f}%"
)


# MATCHED SKILLS
 
print()

print("Matched Skills:")

if len(matched_skills) > 0:

    for skill in matched_skills:

        print(
            f"  [✓] {skill.title()}"
        )

else:

    print("  None")


# MISSING SKILLS

print()

print("Missing Skills:")

if len(missing_skills) > 0:

    for skill in missing_skills:

        print(
            f"  [X] {skill.title()}"
        )

else:

    print("  None")


# SUGGESTIONS

print()

print("Suggestions:")

if len(missing_skills) > 0:

    print(
        "Consider learning or adding these skills:"
    )

    for skill in missing_skills:

        print(
            f"  - {skill.title()}"
        )

else:

    print(
        "Excellent! Your resume contains "
        "all required skills."
    )


# COMPLETE

print()

print("======================================")
print("        ANALYSIS COMPLETED")
print("======================================")