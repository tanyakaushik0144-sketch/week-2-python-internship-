students=[
    ("aman",85),
    ("riya",95),
    ("rahul",70),
    ("neha",90)
]
students.sort(key=lambda x:x[1]) 
print("sorted by marks:",students)