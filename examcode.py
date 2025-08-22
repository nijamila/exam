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
        student = next((s for s in self.students if s.user_id == student_id), None)
        if student:
            self.students.remove(student)
            print(f"{student.name} kursdan o‘chirildi.")
        else:
            print("Bunday ID bilan student topilmadi.")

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
        self.teachers = []
        self.students = []

    def add_teacher(self, teacher):
        self.teachers.append(teacher)

    def remove_teacher(self, teacher_id):
        teacher = next((t for t in self.teachers if t.user_id == teacher_id), None)
        if teacher:
            self.teachers.remove(teacher)
            print(f"Teacher {teacher.name} o‘chirildi.")
        else:
            print("Bunday ID bilan teacher topilmadi.")

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student_id):
        student = next((s for s in self.students if s.user_id == student_id), None)
        if student:
            self.students.remove(student)
            print(f"Student {student.name} o‘chirildi.")
        else:
            print("Bunday ID bilan student topilmadi.")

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
        return self.grades


def manage_center():
    admin = Admin(1, "admin", "admin", "1234")
    teacher1 = Teacher(2, "Khumoyun", "Khumoyun", "111")
    student1 = Student(3, "Jamila", "jamila", "222")

    admin.add_teacher(teacher1)
    admin.add_student(student1)

    course_list = []

    while True:
        print("=== Jamila o'quv markazi tizimiga xush kelibsiz! ===")
        username = input("Username: ")
        password = input("Password: ")

        users = [admin] + admin.teachers + admin.students
        current_user = next((u for u in users if u.login(username, password)), None)

        if not current_user:
            print("Login yoki parol noto‘g‘ri!")
            continue

        print(f"\nXush kelibsiz, {current_user.name}! Rolingiz: {current_user.role}")

        if current_user.role == "Admin":
            while True:
                print("\n--- Admin menyusi ---")
                print("1. Teacher qo'shish")
                print("2. Teacher o'chirish")
                print("3. Student qo'shish")
                print("4. Student o'chirish")
                print("5. Kurs yaratish")
                print("6. Teacher'ni kursga assign qilish")
                print("7. Logout")
                print("0. Dasturdan chiqish")
                tanlov = input("Tanlov: ")

                if tanlov == "1":
                    tid = int(input("ID: "))
                    name = input("Ism: ")
                    uname = input("Username: ")
                    pw = input("Parol: ")
                    t = Teacher(tid, name, uname, pw)
                    admin.add_teacher(t)
                    print(f"Teacher {name} qo'shildi.")
                elif tanlov == "2":
                    tid = int(input("Teacher ID: "))
                    admin.remove_teacher(tid)
                elif tanlov == "3":
                    sid = int(input("ID: "))
                    name = input("Ism: ")
                    uname = input("Username: ")
                    pw = input("Parol: ")
                    s = Student(sid, name, uname, pw)
                    admin.add_student(s)
                    print(f"Student {name} qo'shildi.")
                elif tanlov == "4":
                    sid = int(input("Student ID: "))
                    admin.remove_student(sid)
                elif tanlov == "5":
                    cid = int(input("Kurs ID: "))
                    title = input("Kurs nomi: ")
                    c = Course(cid, title)
                    admin.create_course(course_list, c)
                    print(f"Kurs {title} yaratildi.")
                elif tanlov == "6":
                    tid = int(input("Teacher ID: "))
                    cid = int(input("Kurs ID: "))
                    teacher = next((t for t in admin.teachers if t.user_id == tid), None)
                    course = next((c for c in course_list if c.course_id == cid), None)
                    if teacher and course:
                        admin.assign_teacher(course, teacher)
                        print(f"{teacher.name} {course.title} kursiga assign qilindi.")
                    else:
                        print("Noto'g'ri ID.")
                elif tanlov == "7":
                    current_user.logout()
                    break  # 🔥 Logout → qaytadan login
                elif tanlov == "0":
                    print("Dastur tugadi.")
                    return

        elif current_user.role == "Teacher":
            while True:
                print("\n--- Teacher menyusi ---")
                print("1. Kursga dars qo'shish")
                print("2. Studentlarga baho qo'yish")
                print("3. Kursdagi studentlarni ko'rish")
                print("7. Logout")
                print("0. Dasturdan chiqish")
                tanlov = input("Tanlov: ")

                if tanlov == "1":
                    if not course_list:
                        print("Kurs mavjud emas.")
                        continue
                    cid = int(input("Kurs ID: "))
                    course = next((c for c in course_list if c.course_id == cid), None)
                    if course:
                        title = input("Dars nomi: ")
                        content = input("Dars mazmuni: ")
                        current_user.add_lesson(course, title, content)
                        print("Dars qo'shildi.")
                elif tanlov == "2":
                    sid = int(input("Student ID: "))
                    cid = int(input("Kurs ID: "))
                    grade = int(input("Baho: "))
                    student = next((s for s in admin.students if s.user_id == sid), None)
                    course = next((c for c in course_list if c.course_id == cid), None)
                    if student and course:
                        current_user.baholash(student, course, grade)
                        print("Baho qo'yildi.")
                elif tanlov == "3":
                    cid = int(input("Kurs ID: "))
                    course = next((c for c in course_list if c.course_id == cid), None)
                    if course:
                        print("Students:", [s.name for s in course.students])
                elif tanlov == "7":
                    current_user.logout()
                    break
                elif tanlov == "0":
                    print("Dastur tugadi.")
                    return

        elif current_user.role == "Student":
            while True:
                print("\n--- Student menyusi ---")
                print("1. Kursga yozilish")
                print("2. Kurslarni ko'rish")
                print("3. Baholarni ko'rish")
                print("7. Logout")
                print("0. Dasturdan chiqish")
                tanlov = input("Tanlov: ")

                if tanlov == "1":
                    cid = int(input("Kurs ID: "))
                    course = next((c for c in course_list if c.course_id == cid), None)
                    if course:
                        current_user.kursga_yozilish(course)
                        print("Kursga yozildingiz.")
                elif tanlov == "2":
                    print(current_user.kurslarni_korish())
                elif tanlov == "3":
                    print(current_user.baholarni_korish())
                elif tanlov == "7":
                    current_user.logout()
                    break
                elif tanlov == "0":
                    print("Dastur tugadi.")
                    return


manage_center()
