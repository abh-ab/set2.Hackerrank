#2D Array - DS
#!/bin/python3

import math
import os
import random
import re
import sys

def hourglassSum(arr):
    max_sum = -63

    for i in range(4):
        for j in range(4):
            total = (
                arr[i][j] + arr[i][j+1] + arr[i][j+2]
                + arr[i+1][j+1]
                + arr[i+2][j] + arr[i+2][j+1] + arr[i+2][j+2]
            )

            if total > max_sum:
                max_sum = total

    return max_sum

if __name__ == '__main__':
    arr = []

    for _ in range(6):
        arr.append(list(map(int, input().rstrip().split())))

    result = hourglassSum(arr)
    print(result)
    

#Sparse Arrays
def matchingStrings(stringList, queries):
    freq = {}

    for s in stringList:
        freq[s] = freq.get(s, 0) + 1

    return [freq.get(q, 0) for q in queries]


n = int(input())
stringList = []

for _ in range(n):
    stringList.append(input().strip())

q = int(input())
queries = []

for _ in range(q):
    queries.append(input().strip())

result = matchingStrings(stringList, queries)

for x in result:
    print(x)
    


#Counting Sort 1
def countingSort(arr):
    result = [0] * 100

    for num in arr:
        result[num] += 1

    return result


n = int(input())
arr = list(map(int, input().split()))

result = countingSort(arr)
print(*result)