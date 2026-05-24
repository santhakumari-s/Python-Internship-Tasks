import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# Read CSV file
data = pd.read_csv("students.csv")

average_marks = data["Marks"].mean()

# Create PDF
pdf = SimpleDocTemplate("Student_Report.pdf")

styles = getSampleStyleSheet()

content = []

title = Paragraph("Student Performance Report", styles['Title'])
content.append(title)

content.append(Spacer(1, 20))

for index, row in data.iterrows():
    text = f"{row['Name']} scored {row['Marks']} marks"
    content.append(Paragraph(text, styles['BodyText']))

content.append(Spacer(1, 20))

avg = Paragraph(f"Average Marks: {average_marks}", styles['BodyText'])
content.append(avg)

pdf.build(content)

print("PDF Report Created Successfully!")
