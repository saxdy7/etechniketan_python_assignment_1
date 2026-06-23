# Q11. Create a list named subjects containing: Python, SQL, Excel, Tableau
#      and perform the following operations.

subjects = ["Python", "SQL", "Excel", "Tableau"]

# a. Display the complete list
print("a. Complete list:", subjects)

# b. Display the first subject and the last subject
print("b. First subject:", subjects[0], "| Last subject:", subjects[-1])

# c. Add one new subject between Python and SQL. Display the updated list
subjects.insert(1, "Statistics")
print("c. After inserting between Python and SQL:", subjects)

# d. Delete Excel from the list and display the updated list
subjects.remove("Excel")
print("d. After deleting Excel:", subjects)

# e. Copy the list into another list
new_list = subjects.copy()
print("e. Copied list:", new_list)

# f. Sort the new list in ascending order
new_list.sort()
print("f. Sorted new list:", new_list)

# g. Check if Excel is present in the list (use appropriate operator)
print("g. Is Excel present in the list?", "Excel" in new_list)
