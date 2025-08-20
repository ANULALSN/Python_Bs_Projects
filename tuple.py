print("\n..Marks....\n")
marks=(80,20,40,60,20)
print("Highest = ",max(marks))
print("Lowest = ",min(marks))
average=sum(marks)/len(marks)
print("Average = ",average)

print("---Days of a week------")
days=("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")
print("First three",days[0:3])
print("Weekends",days[-2:])
if "Friday" in days:
    print("Exists")
else:
    print("No")

print("__Names___")
names=("Asher","Anulal","Ayush","Govind","Asher")
print(names)
print(names.index("Anulal"))
print(names.count("Asher"))