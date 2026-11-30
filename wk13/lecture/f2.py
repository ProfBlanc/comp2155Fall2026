import json

courses = [
    {
        "code": "comp2155",
        "title": "Network Automation",
        "lecture_time": 10,
        "lab_time": 9
    },
    {
        "code": "comp1234",
        "title": "Other Course",
        "lecture_time": 13,
        "lab_time": 15
    },
]

"""
Title           Code        Lab Time        Lecture Time        

Network Auto    comp2155    9               10
Other Course    comp1234    13              15

"""
json_string = json.dumps(courses, indent=4, sort_keys=True)
print(json_string)

with open("data.json", "w") as fo:
    json.dump(courses, fo)

with open("data.json", "r") as fo:
    print(json.load(fo))