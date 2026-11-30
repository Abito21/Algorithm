"""
Problem:
Description:
Basic regex tasks. Write a function that takes in a numeric code of any length (passed as an integer). The function should check if the code begins with 1, 2, or 3 and return true if so. Return false otherwise.

You can assume the input will always be a number.

Link : https://www.codewars.com/kata/56a25ba95df27b7743000016
"""

# Solution:
def validate_code(code):
    while code >= 10:
        code //= 10

    return code == 1 or code == 2 or code == 3
