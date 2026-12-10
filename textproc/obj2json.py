import json
class Person:
    def __init__(self, name, residence):
        self.name = name
        self.residence = residence

person_list = [
	Person('Robinson Crusoe', 'UK'),
	Person('Ian Darwin', 'CA'),
	Person('Taylor Swift', 'US'),
]

# prints the names and values of an object as
# a dictionary, i.e., for the first person, prints
# {'name': 'Robinson Crusoe', 'residence': 'UK'}
def get_attr_names_values(obj):
    return vars(obj)

person_json = json.dumps(person_list, default=get_attr_names_values)
print(person_json)
