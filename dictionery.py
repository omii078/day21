name = {
    "name" : ("omkar","ninad","palash"),
    "age" : 12,
    "year" : 2026,
    "year" : 2016
}
print(len(name))
print(name["name"])
name["age"] = 22
print(name["age"])
name.update({"year" : 2024})
print(name["year"])
name["std"] = 10
print(name)
name.update({"div" : "a"})
print(name)
name.pop("year")
print(name)
name.popitem()
print(name)
del name["name"]
print(name)

student = name.copy()
print(student)

hello = dict(name)
print(hello)