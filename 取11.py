# {'messages': [{'x': 10}, {'x': 11}, {'x': 9}]}

data = {'messages': [{'x': 10}, {'x': 11}, {'x': 9}]}
stp1 = data['messages']
print(stp1)
stp2 = stp1[1]
print(stp2)
stp3 = stp2['x']
print(stp3)

a = {'messages': [{'x': 10}, {'x': 11}, {'x': 9}]}
print(data['messages'][1]['x'])
