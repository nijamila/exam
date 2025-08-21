class User:
    def __init__(self, user_id, name, username, password, role):
        self.user_id = user_id
        self.name = name
        self.username = username
        self.password = password
        self.role = role

    def login(self, username, password):
        return self.username == username and self.password == password

    def logout(self):
        print(f"{self.name} tizimdan chiqdi.")


class Course:
    def __init__(self, course_id, title):
        self.course_id = course_id
        self.title = title
        self.teacher = None
        self.students = []
        self.lessons = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student_id):
        yangi_students = []
        for student in self.students:
            if student.user_id != student_id:
                yangi_students.append(student)
        self.students = yangi_students

    def add_lesson(self, lesson):
        self.lessons.append(lesson)


class Lesson:
    def __init__(self, title, content):
        self.title = title
        self.content = content


class Admin(User):
    def __init__(self, user_id, name, username, password):
        super().__init__(user_id, name, username, password, "Admin")
        self.managed_courses = []

    def add_teacher(self, teacher_list, teacher):
        teacher_list.append(teacher)

    def remove_teacher(self, teacher_list, teacher_id):
        yangi_teachers = []
        for teacher in self.teachers:
            if teacher.user_id != teacher_id:
                yangi_teachers.append(teacher)
        self.teachers = yangi_teachers

    def add_student(self, student_list, student):
        student_list.append(student)

    def remove_student(self, student_id):
        yangi_students = []
        for student in self.students:
            if student.user_id != student_id:
                yangi_students.append(student)
        self.students = yangi_students

    def create_course(self, course_list, course):
        course_list.append(course)
        self.managed_courses.append(course)

    def assign_teacher(self, course, teacher):
        course.teacher = teacher
        teacher.assigned_courses.append(course)


class Teacher(User):
    def __init__(self, user_id, name, username, password):
        super().__init__(user_id, name, username, password, "Teacher")
        self.assigned_courses = []

    def add_lesson(self, course, lesson_title, lesson_content):
        lesson = Lesson(lesson_title, lesson_content)
        course.add_lesson(lesson)

    def baholash(self, student, course, grade):
        student.grades[course.title] = grade

    def view_students(self, course):
        return [s.name for s in course.students]


class Student(User):
    def __init__(self, user_id, name, username, password):
        super().__init__(user_id, name, username, password, "Student")
        self.enrolled_courses = []
        self.grades = {}

    def kursga_yozilish(self, course):
        self.enrolled_courses.append(course)
        course.add_student(self)

    def kurslarni_korish(self):
        return [c.title for c in self.enrolled_courses]

    def baholarni_korish(self):
        return self.grade