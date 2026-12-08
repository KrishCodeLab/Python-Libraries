# Student Performance Analyzer
import numpy as np

names=np.array(["Krishna","Rahul","Sneha","Arjun","Siddhi","Sara"])
subjects=np.array(["Python","Maths","English","DSA","Networking","DBMS"])
marks=np.array([[99,98,95,96,93,98],
                [87,67,79,82,94,98],
                [78,69,89,93,73,84]
                ,[98,85,79,90,59,61]
                ,[89,49,81,86,90,93]
                ,[99,67,98,72,77,93]
                ])

print("STUDENT PERFORMANCE ANALYZER")
print("=" * 100)

print(f"{'id':<8}{'Name':<12}",end="")

for subject in subjects:
  print(f"{subject:<14}",end="")

print()

print("="* 100)