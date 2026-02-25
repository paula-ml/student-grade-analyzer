data = [
    ("alice", {"math": 90, "english": 85}),
    ("bob", {"math": 78, "english": 92}),
    ("alice", {"math": 95, "science": 88}),
    ("bob", {"science": 80}),
    ("carol", {"math": 100, "english": 90}),
]
result = {}
for name,grades in data :
    if name not in result:
        result[name]={}
    for subject,grade in grades.items():
        if subject not in result[name] or grade > result[name][subject]:
            result[name][subject]=grade

#{'alice': {'math': 95, 'english': 85, 'science': 88},
#  'bob': {'math': 78, 'english': 92, 'science': 80},
#  'carol': {'math': 100, 'english': 90}}
top_students = set()
ranking_dict ={} 
for topnames,topgrades in result.items():
    total = 0 
    count = 0
    for grade in topgrades.values():
        total+=grade
        count+=1 
        ranking_dict[topnames]=round(total/count)
    if total/count > 90 : 
        top_students.add(topnames)

sorted_ranking_list = sorted(ranking_dict.items() , key=lambda x : x[1],  reverse=True)
beforelast_tuple = tuple(sorted_ranking_list)
ranking_tuple = tuple(name for name,score in beforelast_tuple)
print(result)
print(top_students)
print(ranking_tuple)
