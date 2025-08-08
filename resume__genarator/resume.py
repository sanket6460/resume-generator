from docx import Document

def get_input(prompt):
    return input(prompt).strip()

def get_list_input(prompt):
    items = []
    print(prompt + " (Enter 'done' to finish):")
    while True:
        item = input("> ")
        if item.lower() == 'done':
            break
        items.append(item)
    return items

def generate_resume(data, filename="resume.docx"):
    doc = Document()
    
    # Header
    doc.add_heading(data['name'], 0)
    doc.add_paragraph(data['contact'])

    # Bio
    doc.add_heading('Summary', level=1)
    doc.add_paragraph(data['bio'])

    # Skills
    doc.add_heading('Skills', level=1)
    doc.add_paragraph(", ".join(data['skills']))

    # Experience
    doc.add_heading('Experience', level=1)
    for exp in data['experience']:
        doc.add_paragraph(exp, style='List Bullet')

    # Projects
    doc.add_heading('Projects', level=1)
    for project in data['projects']:
        doc.add_paragraph(project, style='List Bullet')

    # Education (Optional)
    if data['education']:
        doc.add_heading('Education', level=1)
        for edu in data['education']:
            doc.add_paragraph(edu, style='List Bullet')

    doc.save(filename)
    print(f"✅ Resume generated: {filename}")

def main():
    print("📝 Welcome to the Resume Generator\n")

    data = {
        'name': get_input("Full Name: "),
        'contact': get_input("Contact Info (Email / Phone / LinkedIn): "),
        'bio': get_input("Short Bio / Summary: "),
        'skills': get_input("Skills (comma separated): ").split(','),
        'experience': get_list_input("Enter your Work Experience"),
        'projects': get_list_input("Enter your Projects"),
        'education': get_list_input("Enter your Education Details (Optional)"),
    }

    generate_resume(data)

if __name__ == "__main__":
    main()
