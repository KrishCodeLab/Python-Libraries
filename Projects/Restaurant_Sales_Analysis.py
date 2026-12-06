# Advance operation with business example : 
# Data structure 
# [returant_id , 2021,2022,2023,2024]
import numpy as np
sales_data=np.array([
  [1,150000,180000,220000,250000],
  [2,120000,140000,160000,190000],
  [3,200000,230000,240000,270000],
  [4,180000,210000,240000,270000],
  [5,160000,185000,205000,230000]
])

# Zomato Sales Analysis
print("===========Restaurant Sales Analysis=============")
print("\nSales data shape : ",sales_data.shape)
print("\nSample data for 1st 3 restaurant : ",sales_data[0:3])


# Total sales of Restaurant per year
print(np.sum(sales_data,axis=0)) 

# print yearly sales
# [:]	Select all rows
# [1:]	Select columns starting from index 1 until the end
yearly_sales=np.sum(sales_data[:,1:],axis=0)
print(yearly_sales)

# Minimum sales of per restaurant

print("Minimum Sale : ")
min_sales=np.min(sales_data[:,1:],axis=1)
print(min_sales)


# Lowest sale of the year
print("Lowest sale of year : ")
lowest_sale=np.min(sales_data[:,1:],axis=0)
print(lowest_sale)

# Maximum sale of per restaurant

print("Maximum Sale : ")
max_sales=np.max(sales_data[:,1:],axis=1)
print(max_sales)


# Highest sale of the year
print("Highest sale of the year : ")
highest_sale=np.max(sales_data[:,1:],axis=0)
print(highest_sale)

# Average sale of per restaurant

print("Average Sale : ")
avg_Sale=np.mean(sales_data[:,1:],axis=1)
print(avg_Sale)

# Average sale of the year
print("Average sale of the year : ")
avg_Sale=np.mean(sales_data[:,1:],axis=0)
print(avg_Sale)

# Total sale of each restaurant
print("Total sale of each restaurant : ")
total_sale=np.sum(sales_data[:,1:],axis=1)
print(total_sale)

# Highest sale :
highest=np.max(np.sum(sales_data[:,1:],axis=1))

print("Highest sale : ")

best_index = np.argmax(np.sum(sales_data[:,1:],axis=1))

best_restaurant=sales_data[best_index]
print("================Best Performing Restaurant================")
print("Restaurant ID:", best_restaurant[0])
print("Total Revenue:", highest)
print("Complete Information:", best_restaurant)



# Lowest sale : 
lowest=np.min(np.sum(sales_data[:,1:],axis=1))
worst_index=np.argmin(np.sum(sales_data[:,1:],axis=1))
worst_restaurant=sales_data[worst_index]
print("================Worst Performing Restaurant================")
print("Restaurant ID:", worst_restaurant[0])
print("Total Revenue:", lowest)
print("Complete Information:", worst_restaurant)

print(lowest)
# # Rank Restaurant 
# print("Sum for ranking")
# revenue=np.sum(sales_data[:,1:],axis=1)
# print(revenue)
