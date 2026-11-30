-----------2D MATRIX PATTERN-------
-------- LOWER TRRIANGULAR MATRIX
nums = [[5,10,8],[7,6,3],[2,1,9]]

rows = len(nums)
cols = len(nums[0])

for i in range(0, rows):
    for j in range(0, cols):
        if i < j:
            print("*", end=" ")
        else:
            print(nums[i][j], end=" ")
    print()
------------UPPER TRIANGULAR MATRIX------
nums = [[5,10,8],[7,6,3],[2,1,9]]

rows = len(nums)
cols = len(nums[0])

for i in range(0, rows):
    for j in range(0, cols):
        if j>=i:
            print(nums[i][j], end=" ")
        else:
            print("*", end=" ")
    print()
-------------DIAGNOAL ELEMENTS --------
nums = [[5,10,8],[7,6,3],[2,1,9]]

rows = len(nums)
cols = len(nums[0])

for i in range(0, rows):
    for j in range(0, cols):
        if j==i:
            print(nums[i][j], end=" ")
        else:
            print("*", end=" ")
    print()

------------TRANSPOSE OF A MATRIX-------
nums = [[5,8,9],[10,7,6],[3,1,2]]
rows = len(nums)
cols = len(nums[0])
result  = [[0] * cols for _ in range(cols)]
for i in range(0,rows):
  for j in range(0,cols):
    result[j][i] = nums[i][j]
print(result)


--------------ROTATE THE MATRIX--------
matrix=[[1,2,3],[4,5,6],[7,8,9]]
n=len(matrix)
result = [[0] * n for _ in range(n)]
for i in range(0,n):
  for j in range(0,n):
    result[j][i] = matrix[i][j]
for i in range(0,n):
  for j in range(0,n):
    matrix[i][j] = result[j][n-1-i]
print(matrix)
