import csv
import random

# Config
students = 2400
sections = 750
sectionTimes = [30, 45, 60] # mins

studentMinSections = 1
studentMaxSections = 5

studentOutput = "students.csv"
sectionOutput = "sections.csv"

studentRows = [
    ["StudentId", "Sections"]
]

sectionRows = [
    ["SectionId", "Time"]
]

# Generate all sections
for sectionId in range(0, sections):
    sectionRows.append([sectionId, sectionTimes[random.randint(0, len(sectionTimes) - 1)]])

with open(f'{sectionOutput}', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(sectionRows)

# Generate all students, with a set amount of sections
for studentId in range(0, students):
    studentSectionCount = random.randint(studentMinSections, studentMaxSections)
    studentSections = set()
    
    while len(studentSections) != studentSectionCount:
        studentSections.add(random.randint(0, sections - 1))
    
    studentRows.append([studentId, studentSections])

with open(f'{studentOutput}', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(studentRows)