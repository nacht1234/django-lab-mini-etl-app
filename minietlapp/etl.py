import csv
from .models import StudentRaw, StudentClean

def run_etl():
    StudentRaw.objects.all().delete()
    StudentClean.objects.all().delete()

    with open("students.csv", newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            StudentRaw.objects.create(
                student_id = row['id'],
                name = row['name'],
                course = row['course']
            )
    
    raw_data = StudentRaw.objects.all()
    for row in raw_data:
        name = row.name if row.name else "Uknown Name"
        course = row.course if row.course else "Undeclared"

        StudentClean.objects.create(
            student_id = row.student_id,
            name = name,
            course = course
        )