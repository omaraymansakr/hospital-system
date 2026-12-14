from person import person
class staff(person):
    def __init__(self,name,age,gender,position:str):
        super().__init__(name,age,gender)
        self.position = position
    def view_staff_info(self):
        return self.position