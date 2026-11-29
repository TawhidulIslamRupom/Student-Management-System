class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email
        self.age = age
        self.department = department
    def display_info(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Email:", self.__email)
        print("Age:", self.age)
        print("Department:", self.department)

    def calculate_result(self,*marks):
        total=sum(marks)
        avg=total/len(marks)
        print("Average Result:", avg)
    def get_student_type(self):
        return "Student"

class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester
    def display_info(self):
        super().display_info()
        print("Semester:", self.semester)
def get_student_type(self):
        return "Undergraduate Student"

class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    def display_info(self):
        super().display_info()
        print("Research Topic:", self.research_topic)

    def get_student_type(self):
        return "Graduate Student"

s1 = Student("Tawhidul", "118","Tawhidul18@gmail.com",25, "CSE")
s2 = UndergraduateStudent("Taw", "119","taw119@gmail.com",26, "CSE","9")
s3 = GraduateStudent("Rupom", "120","Rupom@gmail.com",27, "CSE", "Machine Learning")

print("Student Information")

s1.display_info()
print("Student Type:",s1.get_student_type())
print("Undergraduate Student Information")
s2.display_info()
print("Student Type:",s2.get_student_type())
print("Graduate Student Information")
s3.display_info()
print("Student Type:", s3.get_student_type())
print("Student Results")

s1.calculate_result(95,90,98)
s2.calculate_result(92,96)
s3.calculate_result(95,97,98)
