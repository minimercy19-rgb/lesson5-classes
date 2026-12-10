#Student management system

class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self._grades = {}

    def add_grade(self, course_code, score):
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100")

        self._grades[course_code] = score

    def get_average(self):
        if not self._grades:
            return 0.0

        return sum(self._grades.values()) / len(self._grades)

    def __repr__(self):
        return f"ID: {self.student_id} | {self.name} | GPA Avg: {self.get_average():.1f}%"


class Course:
    def __init__(self, course_code, title):
        self.course_code = course_code
        self.title = title
        self.enrolled_students = []

    def enroll_student(self, student):
        if not isinstance(student, Student):
            raise TypeError("Only Student objects can be enrolled")

        if student not in self.enrolled_students:
            self.enrolled_students.append(student)

    def get_class_average(self):
        if not self.enrolled_students:
            return 0.0

        scores = [
            student._grades[self.course_code]
            for student in self.enrolled_students
            if self.course_code in student._grades
        ]

        if not scores:
            return 0.0

        return sum(scores) / len(scores)


class StudentManager:
    def __init__(self):
        self.students = {}
        self.courses = {}

    def add_student(self, student_id, name):
        if student_id in self.students:
            raise ValueError("Student ID already exists")

        student = Student(student_id, name)
        self.students[student_id] = student
        return student

    def create_course(self, course_code, title):
        if course_code in self.courses:
            raise ValueError("Course already exists")

        course = Course(course_code, title)
        self.courses[course_code] = course
        return course

    def enroll_student(self, student_id, course_code):
        if student_id not in self.students:
            raise ValueError("Student not found")

        if course_code not in self.courses:
            raise ValueError("Course not found")

        student = self.students[student_id]
        course = self.courses[course_code]

        course.enroll_student(student)

    def record_grade(self, student_id, course_code, score):
        if student_id not in self.students:
            raise ValueError("Student not found")

        if course_code not in self.courses:
            raise ValueError("Course not found")

        student = self.students[student_id]
        course = self.courses[course_code]

        if student not in course.enrolled_students:
            raise ValueError("Student is not enrolled in this course")

        student.add_grade(course_code, score)

    def get_top_student(self):
        if not self.students:
            return None

        return max(
            self.students.values(),
            key=lambda student: student.get_average()
        )


def main():
    manager = StudentManager()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Create Course")
        print("3. Enroll Student")
        print("4. Record Grade")
        print("5. View All Students")
        print("6. View Course Class Average")
        print("7. View Top Performing Student")
        print("8. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                student_id = input("Enter student ID: ")
                name = input("Enter student name: ")

                student = manager.add_student(student_id, name)
                print("Student added successfully!")
                print(student)

            elif choice == "2":
                course_code = input("Enter course code: ")
                title = input("Enter course title: ")

                manager.create_course(course_code, title)
                print("Course created successfully!")

            elif choice == "3":
                student_id = input("Enter student ID: ")
                course_code = input("Enter course code: ")

                manager.enroll_student(student_id, course_code)
                print("Student enrolled successfully!")

            elif choice == "4":
                student_id = input("Enter student ID: ")
                course_code = input("Enter course code: ")
                score = float(input("Enter student score: "))

                manager.record_grade(student_id, course_code, score)
                print("Grade recorded successfully!")

            elif choice == "5":
                if not manager.students:
                    print("No students registered.")
                else:
                    for student in manager.students.values():
                        print(student)

            elif choice == "6":
                course_code = input("Enter course code: ")

                if course_code not in manager.courses:
                    raise ValueError("Course not found")

                course = manager.courses[course_code]
                print(f"Class average: {course.get_class_average():.2f}%")

            elif choice == "7":
                top_student = manager.get_top_student()

                if top_student is None:
                    print("No students registered.")
                else:
                    print("Top performing student:")
                    print(top_student)

            elif choice == "8":
                print("Exiting Student Management System. Goodbye!")
                break

            else:
                print("Invalid choice. Please try again.")

        except (ValueError, TypeError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()

    def __init__(self):
        pass    