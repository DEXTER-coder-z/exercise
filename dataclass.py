from dataclasses import dataclass


@dataclass
class Student:
    name:str
    score:int


小明=Student("小明",85)
小红=Student("小红",92)

print(小明)

if 小明==小红:
    print('错误')
else:
    print('zhengque')
