import json

class SaveManager:

    FILE = "data.json"

    @staticmethod
    def save_data(university):
        data = {}

        for fname, fac in university.faculties.items():
            data[fname] = {
                "field": fac.field,
                "students": [{"name": s.name, "email": s.email} for s in fac.students],
                "graduates": [{"name": s.name, "email": s.email} for s in fac.graduates],
            }

        with open(SaveManager.FILE, "w") as f:
            json.dump(data, f, indent=4)

        print("Data saved!")

    @staticmethod
    def load_data(university):
        try:
            with open(SaveManager.FILE, "r") as f:
                data = json.load(f)
        except:
            return  

        from main import Faculty, Student 

        for fname, info in data.items():
            fac = Faculty(fname, info["field"])

            for s in info["students"]:
                fac.students.append(Student(s["name"], s["email"]))

            for s in info["graduates"]:
                fac.graduates.append(Student(s["name"], s["email"]))

            university.faculties[fname] = fac

        print("Data loaded successfully.")
