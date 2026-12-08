# Student Performance Analyzer
import numpy as np

names=np.array(["Krishna","Rahul","Sneha","Arjun","Siddhi","Sara"])
subjects=np.array(["Python","Maths","English","WebDev","Networking","DBMS"])
marks=np.array([[99,98,95,96,93,98],
                [87,67,79,82,94,98],
                [78,69,89,93,73,84]
                ,[98,85,79,90,59,61]
                ,[89,49,81,86,90,93]
                ,[99,67,98,72,77,93]
                ])
student_id=np.array([101,102,103,104,105,106])

print("STUDENT PERFORMANCE ANALYZER")
print("=" * 100)

print(f"{'id':<8}{'Name':<12}",end="")

for subject in subjects:
  print(f"{subject:<15}",end="")

print()

print("="* 100)


for i in range(len(student_id)):
  print(f"{student_id[i]:<8}{names[i]:<12}",end="")

  for j in range(len(subjects)):
    print(f"{marks[i][j]:<15}",end="")

  print()

print()
# Calculate Student Average Marks :
Average_marks=np.mean(marks)
print(f"Average Marks of Students : {Average_marks:.2f}")


# Calculating Total Marks for each student
print("Total Marks : ")
for i in range(len(student_id)):
  print(f"{'Total Marks of ':<8} {names[i] +' is :' :<14}",end="")
  total_marks=np.sum(marks[i])
  print(f"{total_marks}")

  