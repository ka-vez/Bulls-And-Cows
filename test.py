# import json

# with open('score.json', 'r') as file:
#     data = json.load(file)
#     print(data)

# new_dict = {'9 ': 6}
# data.append(new_dict)

# with open('score.json', 'w') as data_file:
#     #saving updated data
#     json.dump(data, data_file, indent=4, sort_keys=True, separators=(" = "))

# with open('score.json', 'r') as file:
#     data = json.load(file)
#     print(data)

data = "High score: "
print(data.split(':'))
no_data = data.split(':')[1].strip()
print(no_data)
print("" == no_data)
print(type(data.split(':')[1].strip()))