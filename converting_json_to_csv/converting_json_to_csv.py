import json
import csv

path = "C:\\Users\\damia\\Desktop\\python_stuff\\own_work\\python-mini-projects\\converting_json_to_csv\\jsonFile.json"

with open(file=path, mode="r") as f:
    json_file_content = f.read()
print(json_file_content)

with open(file=path, newline="") as m:
    output = m.write(json_file_content)
print(output)