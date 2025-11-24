class Student:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.name} ({self.email})"


class Faculty:
    def __init__(self, name, field):
        self.name = name
        self.field = field
        self.students = []     
        self.graduates = []    

    def add_student(self, student):
        self.students.append(student)

    def graduate_student(self, email):
        for s in self.students:
            if s.email == email:
                self.students.remove(s)
                self.graduates.append(s)
                return True
        return False

    def belongs(self, email):
        for s in self.students:
            if s.email == email:
                return "Student is enrolled."
        for s in self.graduates:
            if s.email == email:
                return "Student studied here and graduated."
        return "Student not found."

    def __str__(self):
        return f"Faculty: {self.name} | Field: {self.field}"


class University:
    def __init__(self):
        self.faculties = {}  # key = faculty name

    def add_faculty(self, name, field):
        if name in self.faculties:
            print("Faculty already exists!")
        else:
            self.faculties[name] = Faculty(name, field)
            print(f"Faculty '{name}' created.")

    def add_student_to_faculty(self, faculty_name, name, email):
        if faculty_name not in self.faculties:
            print("Faculty not found!")
            return

        student = Student(name, email)
        self.faculties[faculty_name].add_student(student)
        print(f"Student '{name}' added to '{faculty_name}'.")

    def graduate_student(self, faculty_name, email):
        if faculty_name not in self.faculties:
            print("Faculty not found!")
            return

        if self.faculties[faculty_name].graduate_student(email):
            print("Student graduated successfully.")
        else:
            print("Student not found.")

    def search_student(self, email):
        for name, faculty in self.faculties.items():
            for s in faculty.students:
                if s.email == email:
                    print(f"Student is enrolled in faculty: {name}")
                    return
            for s in faculty.graduates:
                if s.email == email:
                    print(f"Student graduated from faculty: {name}")
                    return
        print("Student not found in any faculty.")

    def display_faculties(self):
        if not self.faculties:
            print("No faculties registered.")
        else:
            for f in self.faculties.values():
                print(f)

    def display_faculties_by_field(self, field):
        found = False
        for f in self.faculties.values():
            if f.field == field:
                print(f.name)
                found = True
        if not found:
            print("No faculties found for this field.")

def batch_enroll(university, faculty_name):
    try:
        with open("students_batch.txt", "r") as f:
            lines = f.readlines()

        for line in lines:
            line = line.strip()
            if not line:
                continue

            try:
                name, email = line.split(",")
            except ValueError:
                print(f"Invalid line format: '{line}' (expected Name,email)")
                continue

            university.add_student_to_faculty(faculty_name, name, email)

        print("Batch enrollment completed!")

    except FileNotFoundError:
        print("Error: students_batch.txt file not found.")


def main():
    uni = University()

    while True:
        print("\n--- TUM STUDENT MANAGEMENT ---")
        print("1. Create faculty")
        print("2. Add student")
        print("3. Graduate student")
        print("4. Show enrolled students")
        print("5. Show graduates")
        print("6. Check if student belongs")
        print("7. Search student in university")
        print("8. Display all faculties")
        print("9. Display faculties by field")
        print("10. Batch enroll students")
        print("0. Exit")

        choice = input("Choose: ")

        if choice == "1":
            name = input("Faculty name: ")
            field = input("Field: ")
            uni.add_faculty(name, field)

        elif choice == "2":
            faculty = input("Faculty name: ")
            name = input("Student name: ")
            email = input("Student email: ")
            uni.add_student_to_faculty(faculty, name, email)

        elif choice == "3":
            faculty = input("Faculty name: ")
            email = input("Email: ")
            uni.graduate_student(faculty, email)

        elif choice == "4":
            fac = input("Faculty: ")
            if fac in uni.faculties:
                for s in uni.faculties[fac].students:
                    print(s)
            else:
                print("Faculty not found.")

        elif choice == "5":
            fac = input("Faculty: ")
            if fac in uni.faculties:
                for s in uni.faculties[fac].graduates:
                    print(s)
            else:
                print("Faculty not found.")

        elif choice == "6":
            fac = input("Faculty: ")
            email = input("Email: ")
            if fac in uni.faculties:
                print(uni.faculties[fac].belongs(email))
            else:
                print("Faculty not found.")

        elif choice == "7":
            email = input("Email: ")
            uni.search_student(email)

        elif choice == "8":
            uni.display_faculties()

        elif choice == "9":
            field = input("Field: ")
            uni.display_faculties_by_field(field)

        elif choice == "10":
            faculty = input("Faculty to enroll into: ")
            batch_enroll(uni, faculty)

        elif choice == "0":
            print("Bye!")
            break

        else:
            print("Invalid option!")


main()