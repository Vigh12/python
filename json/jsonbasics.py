import json

food_ratings={"organic dog food":2,"human food":10}
json.dumps(food_ratings)


person={
    "name":"Priya",
   "isTall" :True,
    "hobbies":["eating","sleeping"],
    "age":8,
    "address" :{
        "work": None,
        "home":["India","Delhi"]

     },
     "friends":[
         {
             "name":"Neha",
             "hobbies":["eating","sleeping"]
         },
         {
             "name":"Sneha",
             "hobbies":["running","swimming"]
         }
     ]

} 

with open("helloperson.json",mode="w",encoding="utf-8") as write_file:
    json.dump(person,write_file)

   
    


