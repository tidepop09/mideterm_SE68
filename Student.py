class Student:
    def __init__(self, name, student_id, rogistered_courses):
        self.name = name
        self.student_id = student_id
        self.rogistered_courses = rogistered_courses

    def get_info(self):
        return f'Student Name: {self.name}, ID: {self.student_id }, Courses: {", ".join(self.rogistered_courses)}'
    def study(self, subject):
        print(f'{self.name} is studying {subject}.')
    def attend_class(self, class_name):
        print(f'{self.name} is attending {class_name} class.')
    
studentA = Student('tide', '65030045', ['SE', 'RA', 'OS'])
print(studentA.get_info())
studentB = Student('Path', '65030041', ['SE', 'RA', 'OS'])
print(studentB.get_info())
studentC = Student('Path', '65030044', ['SE', 'RA', 'OS'])
print(studentC.get_info())
studentD = Student('Path', '65030043', ['SE', 'RA', 'OS'])
print(studentD.get_info())
studentE = Student('Path', '65030042', ['SE', 'RA', 'OS'])
print(studentE.get_info())
registered_courses = ['SE', 'RA', 'OS']
studentA.study('SE')
studentB.attend_class('RA')
studentC.attend_class('OS')
studentD.attend_class('SE')
studentE.study('RA')

