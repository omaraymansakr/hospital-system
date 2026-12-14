from Department import Department
from hospital import hospital
from patient import patient
from staff import staff

import json
with open("hospital_system/data.json")as f:
    data = json.load(f)

print(data["name"])
print(data["departments"])


# p = patient('ahmad',14,'male','j')
# print(p.name)
# s = staff('yuna',18,'female','doctor')
# print(s.name,s.position)
# d = Department('heart')
# print(d.dept_name)
# d.add_patient(p)
# print(len(d.patient_lst))
# h = hospital('o','alex')
# print(h.location)
# h.add_Department(d)
# print(len(h.Department_lst))