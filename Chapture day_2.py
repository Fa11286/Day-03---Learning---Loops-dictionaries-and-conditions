counter_variable = [ 
 {"company": "amazone" , "status": "applied"},
 {"company": "apple" , "status": "saved"},
 {"company": "samsung" , "status": "saved"},
 {"company": "google", "status": "saved"},
 {"company": "nokia", "status": "applied"}

]
saved = 0
applied = 0
for counter_variable in counter_variable:
 if  counter_variable ["status"] == "saved" :
    saved += 1
    print(counter_variable["company"])
 elif counter_variable ["status"] == "applied" :
   applied += 1

print("saved" , saved)
print("applied" , applied)
