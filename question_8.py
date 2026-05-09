# Q8. Write a Python program to perform union, intersection, symmetric difference, and subset operations on two sets entered by the user.
# Function to perform set operations
def set_operations(set1, set2):
    union = set1.union(set2)
    intersection = set1.intersection(set2)
    symmetric_difference = set1.symmetric_difference(set2)
    subset_check = set1.issubset(set2)

    return union, intersection, symmetric_difference, subset_check  
# Main program
set1 = set(map(int, input("Enter the first set of integers separated by spaces: ").split()))
set2 = set(map(int, input("Enter the second set of integers separated by spaces: ").split()))
union, intersection, symmetric_difference, subset_check = set_operations(set1, set2)
print(f"Union: {union}")
print(f"Intersection: {intersection}")
print(f"Symmetric Difference: {symmetric_difference}")
print(f"Is Set 1 a subset of Set 2? {subset_check}")
#--------------------- output:---------------------
# Enter the first set of integers separated by spaces: 1 46 844 367 33 88 
# Enter the second set of integers separated by spaces: 33 77 22 88 33
# Union: {1, 33, 844, 77, 46, 367, 22, 88}
# Intersection: {88, 33}
# Symmetric Difference: {1, 844, 77, 46, 367, 22}
# Is Set 1 a subset of Set 2? False