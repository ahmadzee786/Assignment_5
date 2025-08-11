students = {
            'rahul': 100, 
             'ravi': 20,
             'ruhaan':56,
             'rakesh': 25
          }
name = input("Enter the name of the student: ")

if name in students:
    print(f"{name}'s  marks: {students[name]}")
else:
    print("Student not found.")