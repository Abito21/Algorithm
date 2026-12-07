"""
Problem:
Description:
Upon arriving at an interview, you are presented with a solid blue cube. The cube is then dipped in red paint, coating the entire surface of the cube. The interviewer then proceeds to cut through the cube in all three dimensions a certain number of times.

Your function takes as parameter the number of times the cube has been cut. You must return the number of smaller cubes created by the cuts that have at least one red face.

To make it clearer, the picture below represents the cube after (from left to right) 0, 1 and 2 cuts have been made.

Examples:
If we cut the cube 2 times, the function should return 26
If we cut the cube 4 times, the function should return 98

Solution:
Mathematical Approach
Instead of counting all the smaller cubes that have at least one red face individually, we can use a simpler approach called **Complementary Counting**.
Since the entire surface of the original cube is covered with red paint, every smaller cube located on the outer layer will have at least one red face. On the other hand, the smaller cubes completely surrounded by other cubes (the inner cubes) will remain blue because they are not exposed to the painted surface.
Therefore, we can calculate the number of smaller cubes with at least one red face by subtracting the number of unpainted inner cubes from the total number of smaller cubes.
If the cube is cut `n` times in all three dimensions, each dimension will be divided into `n + 1` smaller sections. Thus, the total number of smaller cubes is:
(n+1)^3

To calculate the number of inner cubes that have no red faces, we exclude the outermost layer from each dimension. This leaves `n - 1` cubes along each dimension, resulting in:
(n-1)^3

By subtracting the inner cubes from the total cubes, we get:
f(n) = (n+1)^3 - (n-1)^3

Next, expand both expressions using the binomial formula:
= (n^3+3n^2+3n+1)- (n^3-3n^2+3n-1)

By removing the parentheses and combining like terms, the \(n^3\) and \(3n\) terms cancel each other out:
= n^3+3n^2+3n+1-n^3+3n^2-3n+1

Finally, we obtain the simplified formula:
{f(n)=6n^2+2}

Special Case: When `n = 0`, no cuts are made, so the original cube remains intact and all six of its faces are painted red. Therefore, the result must be `1` instead of applying the simplified formula.
This mathematical approach allows us to solve the problem in constant time, \(O(1)\), without using loops, simulations, or additional data structures.

Link : https://www.codewars.com/kata/5763bb0af716cad8fb000580
"""

# Solution:
def count_squares(cuts):
    if cuts == 0:
        return 1
    
    return 6 * cuts * cuts + 2
