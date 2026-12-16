from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age : int
    reg_num : str
    cgpa : float

    def safe_score(self,limit:float=7.00)-> bool:
        return self.cgpa >= limit
    

xyz = Student("xyz",20,"abc123",7.1)

mno = Student("mno",21,"def456",6.9)

print(xyz.safe_score())
print(mno.age)
print(xyz.reg_num)
