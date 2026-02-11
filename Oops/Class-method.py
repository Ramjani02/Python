#class method
class student:
    school="xyz"
    college="jmc"
    def __init__(self,name):
        self.name=name
    @classmethod
    def get_school(school):#inside ()->this we can put anything
        return school.school
    def get_college(college):
        return college.college
    def display(self):
        print("name:",self.name)
s1=student("shinchan")
print(s1.get_school())
print(s1.display())
print(s1.get_college())