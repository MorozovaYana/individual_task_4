from abc import ABC

class AcademicPerformance(ABC):
    def __init__(self, subjects, grades):
        self.subjects = subjects
        self.grades = grades
