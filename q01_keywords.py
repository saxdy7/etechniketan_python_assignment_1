# Q1. Write a Python program that prints all the keywords available in Python.

import keyword

print("Python keywords:")
for kw in keyword.kwlist:
    print(kw)

print("\nTotal number of keywords:", len(keyword.kwlist))
