class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer,
                      Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        all_grades = []
        for grade in self.grades.values():
            all_grades.extend(grade)
            sum(all_grades) / len(all_grades)

        return (f'Имя: {self.name} \n'
                f'Фамилия:{self.surname}\n'
                f'Средняя оценка за домашние задания: {sum(all_grades) / len(all_grades)}\n'
                f'Курсы в процессе изучения: {','.join(self.courses_in_progress)}\n'
                f'Завершенные курсы: {','.join(self.finished_courses)}\n')

    def __lt__(self, other):
        self_grades = []
        for grades in self.grades.values():
            self_grades.extend(grades)
        result1 = sum(self_grades) / len(self_grades)

        other_grades = []
        for grades in other_grades.values():
            other_grades.extend(grades)
        result2 = sum(other_grades) / len(other_grades)

        return result1 < result2

    def __gt__(self, other):
        self_grades = []
        for grades in self.grades.values():
            self_grades.extend(grades)
        result1 = sum(self_grades) / len(self_grades)

        other_grades = []
        for grades in other.grades.values():
            other_grades.extend(grades)
        result2 = sum(other_grades) / len(other_grades)

        return result1 > result2

    def __eq__(self, other):
        self_grades = []
        for grades in self.grades.values():
            self_grades.extend(grades)
        result1 = sum(self_grades) / len(self_grades)

        other_grades = []
        for grades in other.grades.values():
            other_grades.extend(grades)
        result2 = sum(other_grades) / len(other_grades)

        return result1 == result2

    def average_homework(self, students, course):
        all_grades = []
        for student in students:
            if course in student.grades:
                all_grades.extend(student.grades[course])
        if not all_grades:
            return f'Список оценок студента {student.name} пуст!\n'
        return sum(all_grades) / len(all_grades)


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        all_grades = []
        for grade in self.grades.values():
            all_grades.extend(grade)
            sum(all_grades) / len(all_grades)

        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {sum(all_grades) / len(all_grades)}\n')

    def __lt__(self, other):
        self_grades = []
        for grades in self.grades.values():
            self_grades.extend(grades)
        result1 = sum(self_grades) / len(self_grades)

        other_grades = []
        for grades in other.grades.values():
            other_grades.extend(grades)
        result2 = sum(other_grades) / len(other_grades)

        return result1 < result2

    def __gt__(self, other):
        self_grades = []
        for grades in self.grades.values():
            self_grades.extend(grades)
        result1 = sum(self_grades) / len(self_grades)

        other_grades = []
        for grades in other.grades.values():
            other_grades.extend(grades)
        result2 = sum(other_grades) / len(other_grades)

        return result1 > result2

    def __eq__(self, other):
        self_grades = []
        for grades in self.grades.values():
            self_grades.extend(grades)
        result1 = sum(self_grades) / len(self_grades)

        other_grades = []
        for grades in other.grades.values():
            other_grades.extend(grades)
        result2 = sum(other_grades) / len(other_grades)

        return result1 == result2

    def average_lecture_grades(self, lecturers, course):
        all_grades = []
        for lecturer in lecturers:
            if course in lecturer.grades:
                all_grades.extend(lecturer.grades[course])
        if not all_grades:
            return f'Список оценок лектора {lecturer.name} пуст!\n'
        return sum(all_grades) / len(all_grades)


class Reviewer(Mentor):
    def __str__(self):
        return (f'Имя: {self.name}\n '
                f'Фамилия: {self.surname}\n')
