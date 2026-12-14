from person import person
class patient(person):
    def __init__(self,name,age,gender,medical_record:str):
        super().__init__(name,age,gender)
        self.medical_record = medical_record
    def view_record(self):
        return self.medical_record