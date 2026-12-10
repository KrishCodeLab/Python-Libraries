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




# Calculating Total and Average of each student

total_marks=np.sum(marks,axis=1) #Total
student_average=np.mean(marks,axis=1) #Average

# Print Student Information
for i in range(len(student_id)):
  print(f"Student ID : {student_id[i]}")
  print(f"Student Name : {names[i]}")
  print(f"Total Marks : {total_marks[i]}")
  print(f"Average Marks : {student_average[i]:.2f}")
  print("*"*50)


# Highest marks in dataset
max_marks=np.max(marks)
max_marks_index=np.argmax(marks)
print(f"Highest Marks : {max_marks}")

min_marks=np.min(marks)
min_marks_index=np.argmax(marks)
print(f"Lowest Marks : {min_marks}")

# Calculate average marks 
Average_marks=np.mean(marks)
print(f"Average Marks of Students : {Average_marks:.2f}")

# Extract python marks of all students
print("*"*100)
print("*"*15," : Python Marks : ","*"*15)
python_marks=marks[:,0]
for i in range(len(names)):
  print(f"{names[i]} marks in python is : ",python_marks[i])
print("*"*100)

# Calculate Average of each subject
print("*"*100)
print("*"*15," : Average Marks of Subjects : ","*"*15)
subjects_average=np.mean(marks[0:,0:],axis=0)
for i in range(len(subjects)):
  print(f"{subjects[i]} average marks : {subjects_average[i]:.2f}")

print("*"*100)