# key error 
Student={
    "name":"hardik",
    "age":"21"
}
try:
    print(Student["name"])

except KeyError:
    print("key u mentioned not found")

