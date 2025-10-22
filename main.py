from  Student import Student
from DesiredPerformance import DesiredPerformance
from RealPerformance import RealPerformance
from StudentData import StudentData
from student_database import StudentDB

st = Student("Yana Morozova", "ІST-31", "25.10.2005", "Solomianska 7A")

real_subjects = ["Math", "Programming", "Data Base", "Philosophy"]
real_grades = [85, 92, 78, 80]

desired_grades = [95, 100, 90, 93]

real_perf = RealPerformance(real_subjects, real_grades)
desired_perf = DesiredPerformance(real_subjects, desired_grades)

student_data = StudentData(st, real_perf, desired_perf)
student_data.display_info()

db = StudentDB()
db.insert_student(
        full_name="Yana Morozova",
        group_number="ІSТ-31",
        birth_date="25.10.2005",
        address="Solomianska 7A",
        real_avg=83.75,
        desired_avg=94.5
    )

print("=== All students in Data Base ===")
db.show_all()


db.update_student(student_id=1, real_avg=85, desired_avg=95)

print("\n===After update ===")
db.show_all()


db.close()