"""
JSON: JavaScript Object Notation
      a universal format that programming languages can
      convert to a specfic data type

In python this data type is dictionary

to use, import the json module

json is sent as a string. Why? Because string data type
is a data type supported by every language

special format: makes the string convertable to json

"""

data = {
    "host": "R1",
    "username": "admin",
    "password": "helloworld",
    "port": 22,
    "index": 1.23,
    "other": True,
    "a": [],
    "b": {"first": 1, "second": 2.2}
}
"""
host        username        password

R1          admin           helloworld
"""



# when is json used: transport/transfer data from one service to another
# API calls

import json

json_string = json.dumps(data, indent=4, sort_keys=True)
print(json_string)
print(type(json_string))

json_object = json.loads(json_string)

print(json_object)
print(type(json_object))

print(json_object['host'])