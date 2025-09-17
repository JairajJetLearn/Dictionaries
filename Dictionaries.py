Sample = {
    "Name": "Jai", 
    "Age": 15
}

print(Sample["Name"])
print(Sample.values())
print(Sample.keys())

sam = ["hello", 9, 9.2, "seven"]
print(sam[3])
print(sam[0:3])

Sample["Profession"] = "Mechanic"
print(Sample)

del Sample["Age"]
print(Sample)

Sample["Name"] = "Bindu"
print(Sample)

Sample["Marks"] = [19, 23, 82, 723]
print(Sample)

print(Sample["Marks"][1])

#The Dictionary below is a nested dictionary

Classroom = {
    "S1": {
        "Age": 14,
        "Marks": [78, 89, 86]
    }, 
    "S2": {
        "Age": 15,
        "Marks": [97, 76, 80]
    }
}
print(Classroom.keys())
print(Classroom.values())