class StudentData:
    def __init__(self, student, real_perf, desired_perf):
        self.student = student
        self.real_performance = real_perf
        self.desired_performance = desired_perf

    def display_info(self):
        print("===== Student Data =====")
        print(f"Full name: {self.student.get_full_name()}")
        print(f"Group: {self.student.get_group_number()}")
        print(f"Birth date: {self.student.get_birth_date()}")
        print(f"Address: {self.student.get_address()}")
        print("\nSubjects:", ", ".join(self.real_performance.subjects))
        print("Real Performance:", self.real_performance.grades)
        print("Average grade (real):", round(self.real_performance.average_grade(), 2))
        print("Desired performance:", self.desired_performance.grades)
        print("Average grade (desired):", round(self.desired_performance.average_grade(), 2))