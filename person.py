class person:
    def __init__(self,name:str,age:int,gender:str):
        self.name = name
        self.age = age
        self.gender = gender

    def view_info(self):
        return self.name,self.age,self.gender