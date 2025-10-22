from  Student import Student
from DesiredPerformance import DesiredPerformance
from RealPerformance import RealPerformance
from StudentData import StudentData

st = Student("Yana Morozova", "ІST-31", "25.10.2005", "Solomianska 7A")

real_subjects = ["Math", "Programming", "Data Base", "Philosophy"]
real_grades = [85, 92, 78, 80]

desired_grades = [95, 100, 90, 93]

real_perf = RealPerformance(real_subjects, real_grades)
desired_perf = DesiredPerformance(real_subjects, desired_grades)

student_data = StudentData(st, real_perf, desired_perf)
student_data.display_info()