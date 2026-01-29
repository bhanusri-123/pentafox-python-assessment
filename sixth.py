n=int(input())
people=[]
for i in range(n):
    name=input()
    age=int(input())
    people.append({'name': name,'age': age})
result={}
for p in people:
    age=p['age']
    if age not in result:
        result[age]=[]
    result[age].append(p['name'])
print(result)