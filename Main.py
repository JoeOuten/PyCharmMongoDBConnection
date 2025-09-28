import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017/")
mydb = client["company"]
mycol = mydb["pythonDeveloper"]
myDict = [{"name": "Harry", "gender": "male", "address": "7th Heaven Lane"}, {"name": "Serena", "address": "Los Angelos"}]
out = mycol.insert_many(myDict)
print(out.inserted_ids)