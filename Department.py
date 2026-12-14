from patient import patient
from staff import staff

class Department:
    def __init__(self,dept_name:str):
        self.dept_name = dept_name
        self.patient_lst:list[patient]=[]
        self.staff_lst:list[staff]=[]

    def add_patient(self,patient:patient):
        self.patient_lst.append(patient)

    def add_staff(self,staff:staff):
        self.staff_lst.append(staff)
        