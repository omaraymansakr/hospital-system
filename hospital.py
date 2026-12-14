from Department import Department
class hospital:
    def __init__(self,name,location):
        self.name = name
        self.location = location
        self.Department_lst:list[Department]=[]
    def add_Department(self,Department:Department):
        self.Department_lst.append(Department)

