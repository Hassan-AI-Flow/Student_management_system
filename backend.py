import hashlib
from abc import ABC, abstractmethod

# Fixed values used in the whole program
PASS_MARK = 40
LOW_ATTENDANCE = 75
LOW_AVERAGE = 50
ATTENDANCE_OPTIONS = (0, 25, 50, 75, 100)
SUBJECT = "OOP"
TEACHER_ID = "admin"
TEACHER_PASSWORD = "teacher123"


# =============== 1. PEOPLE ===============

class Person(ABC):
    """Parent class for Teacher and Student (abstraction)."""

    def __init__(self, name, user_id, password):
        self.name = name
        self.user_id = user_id
        self.__password = self.__hash_password(password)  # private

    def __hash_password(self, password):
        # Scramble the password so plain text is not stored
        return hashlib.sha256(password.encode()).hexdigest()

    def check_password(self, password):
        return self.__password == self.__hash_password(password)

    @abstractmethod
    def dashboard(self):
        pass  # every child class must write its own


class Teacher(Person):  # inheritance

    def dashboard(self):
        return f"Welcome Teacher: {self.name}"


class Student(Person):  # inheritance

    def __init__(self, name, roll_no, password):
        super().__init__(name, roll_no, password)
        self.marks = Marks()            # composition
        self.attendance = Attendance()  # composition

    def dashboard(self):
        return f"Welcome Student: {self.name}"

    def __str__(self):
        return f"{self.name} - {self.user_id}"


# =============== 2. STUDENT RECORDS ===============

class Marks:

    def __init__(self):
        self.__scores = {}  # subject: score

    def set_score(self, subject, score):
        score = float(score)
        if not 0 <= score <= 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__scores[subject] = score

    def get_scores(self):
        return self.__scores.copy()

    def average(self):
        if not self.__scores:
            return 0
        return sum(self.__scores.values()) / len(self.__scores)

    def has_failed(self):
        for score in self.__scores.values():
            if score < PASS_MARK:
                return True
        return False

    def result(self):
        if not self.__scores:
            return "NO MARKS"
        if self.has_failed():
            return "FAIL"
        return "PASS"

    def grade(self):
        if not self.__scores:
            return "-"
        average = self.average()
        if self.has_failed():
            return "F"
        elif average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "F"


class Attendance:

    def __init__(self):
        self.__attended = 0  # classes attended (can be 0.5 etc.)
        self.__total = 0     # classes held

    def mark(self, percent):
        if percent not in ATTENDANCE_OPTIONS:
            raise ValueError("Attendance must be 0, 25, 50, 75 or 100")
        self.__attended += percent / 100
        self.__total += 1

    def percentage(self):
        if self.__total == 0:
            return 0
        return self.__attended / self.__total * 100

    def is_low(self):
        return self.__total > 0 and self.percentage() < LOW_ATTENDANCE


class ReportCard:

    def __init__(self, student):
        self.student = student

    def __str__(self):
        student = self.student
        marks = student.marks

        report = "\n========== REPORT CARD ==========\n"
        report += f"Name: {student.name}\n"
        report += f"Roll No: {student.user_id}\n"
        for subject, score in marks.get_scores().items():
            report += f"{subject}: {score}\n"
        report += f"Average: {marks.average():.2f}\n"
        report += f"Grade: {marks.grade()}\n"
        report += f"Result: {marks.result()}\n"
        report += f"Attendance: {student.attendance.percentage():.2f}%\n"

        if student.attendance.is_low():
            report += "Warning: Low Attendance\n"
        if marks.get_scores() and marks.average() < LOW_AVERAGE:
            report += "Warning: Low Marks\n"

        return report


# =============== 3. MANAGEMENT ===============

class PerformanceTracker:
    """Keeps all students and calculates class results."""

    def __init__(self):
        self.students = {}  # roll number: Student object

    def add_student(self, name, roll_no, password):
        if roll_no in self.students:
            raise ValueError("Student already exists")
        self.students[roll_no] = Student(name, roll_no, password)

    def get_student(self, roll_no):
        if roll_no not in self.students:
            raise ValueError("Student not found")
        return self.students[roll_no]

    def search_by_name(self, name):
        found = []
        for student in self.students.values():
            if name.lower() in student.name.lower():
                found.append(student)
        return found

    def update_student(self, roll_no, new_name):
        self.get_student(roll_no).name = new_name

    def delete_student(self, roll_no):
        self.get_student(roll_no)  # error if not found
        del self.students[roll_no]

    def set_marks(self, roll_no, score):
        self.get_student(roll_no).marks.set_score(SUBJECT, score)

    def mark_attendance(self, roll_no, percent):
        self.get_student(roll_no).attendance.mark(percent)

    def graded_students(self):
        # Only students who have marks
        graded = []
        for student in self.students.values():
            if student.marks.get_scores():
                graded.append(student)
        return graded

    def class_average(self):
        students = self.graded_students()
        if not students:
            return 0
        total = 0
        for student in students:
            total += student.marks.average()
        return total / len(students)

    def pass_percentage(self):
        students = self.graded_students()
        if not students:
            return 0
        passed = 0
        for student in students:
            if not student.marks.has_failed():
                passed += 1
        return passed / len(students) * 100

    def top_three(self):
        def get_average(student):
            return student.marks.average()

        ranked = sorted(self.graded_students(), key=get_average, reverse=True)
        return ranked[:3]


# =============== 4. MENUS ===============

def read_text(message):
    """Ask again until the user types something."""
    while True:
        value = input(message).strip()
        if value:
            return value
        print("This field cannot be empty.")


class Menu(ABC):
    """Common menu loop used by all menus."""

    title = "MENU"

    @abstractmethod
    def options(self):
        pass  # returns {key: (label, method)}

    def run(self):
        options = self.options()
        while True:
            print(f"\n--- {self.title} ---")
            for key, (label, method) in options.items():
                print(f"{key}. {label}")
            print("0. Back / Exit")

            choice = input("Choice: ").strip()
            if choice == "0":
                break
            if choice not in options:
                print("Invalid choice.")
                continue

            label, method = options[choice]
            try:
                method()  # run the chosen action
            except ValueError as error:
                print(f"Error: {error}")


class TeacherMenu(Menu):
    title = "TEACHER MENU"

    def __init__(self, tracker):
        self.tracker = tracker

    def options(self):
        return {
            "1": ("Add student", self.add_student),
            "2": ("View all students", self.view_students),
            "3": ("Search by name", self.search_students),
            "4": ("Update student name", self.update_student),
            "5": ("Delete student", self.delete_student),
            "6": ("Enter marks", self.enter_marks),
            "7": ("Mark attendance", self.mark_attendance),
            "8": ("View report card", self.show_report),
            "9": ("Class statistics", self.show_statistics),
        }

    def ask_student(self):
        return self.tracker.get_student(read_text("Roll No: "))

    def add_student(self):
        name = read_text("Name: ")
        roll_no = read_text("Roll No: ")
        password = read_text("Password: ")
        self.tracker.add_student(name, roll_no, password)
        print("Student added.")

    def view_students(self):
        if not self.tracker.students:
            print("No students yet.")
        for student in self.tracker.students.values():
            print(student)

    def search_students(self):
        found = self.tracker.search_by_name(read_text("Name: "))
        if not found:
            print("No matching student.")
        for student in found:
            print(student)

    def update_student(self):
        student = self.ask_student()
        new_name = read_text("New name: ")
        self.tracker.update_student(student.user_id, new_name)
        print("Student updated.")

    def delete_student(self):
        student = self.ask_student()
        if read_text(f"Delete {student}? (y/n): ").lower() == "y":
            self.tracker.delete_student(student.user_id)
            print("Student deleted.")

    def enter_marks(self):
        student = self.ask_student()
        score = read_text(f"{SUBJECT} marks (0-100): ")
        self.tracker.set_marks(student.user_id, score)
        print("Marks saved.")

    def mark_attendance(self):
        student = self.ask_student()
        percent = int(read_text("Attendance (0/25/50/75/100): "))
        self.tracker.mark_attendance(student.user_id, percent)
        print("Attendance saved.")

    def show_report(self):
        print(ReportCard(self.ask_student()))

    def show_statistics(self):
        print(f"Total students : {len(self.tracker.students)}")
        print(f"Class average  : {self.tracker.class_average():.2f}")
        print(f"Pass percentage: {self.tracker.pass_percentage():.2f}%")
        print("Top three:")
        for student in self.tracker.top_three():
            print(f"  {student.name} - {student.marks.average():.2f}")


class StudentMenu(Menu):
    title = "STUDENT MENU"

    def __init__(self, student):
        self.student = student

    def options(self):
        return {"1": ("View report card", self.show_report)}

    def show_report(self):
        print(ReportCard(self.student))


class MainMenu(Menu):
    """First screen: login for teacher or student."""

    title = "STUDENT MANAGEMENT SYSTEM"

    def __init__(self):
        self.tracker = PerformanceTracker()
        self.teacher = Teacher("Admin", TEACHER_ID, TEACHER_PASSWORD)

    def options(self):
        return {
            "1": ("Teacher login", self.teacher_login),
            "2": ("Student login", self.student_login),
        }

    def teacher_login(self):
        user_id = read_text("ID: ")
        password = read_text("Password: ")
        if user_id == TEACHER_ID and self.teacher.check_password(password):
            print(self.teacher.dashboard())
            TeacherMenu(self.tracker).run()
        else:
            print("Wrong ID or password.")

    def student_login(self):
        student = self.tracker.get_student(read_text("Roll No: "))
        if student.check_password(read_text("Password: ")):
            print(student.dashboard())
            StudentMenu(student).run()
        else:
            print("Wrong password.")


if __name__ == "__main__":
    MainMenu().run()
    print("Goodbye!")