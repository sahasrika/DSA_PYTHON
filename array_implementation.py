—------------5.PROBLEMS IN ARRAYS—--------------
1.Finding largest element in an array
nums=[52,32,-97,99,3,6,7]
print(max(nums))
n=len(nums)
maximum = nums[0]
for i in range(n):
  if nums[i]> maximum:
    maximum = nums[i]
print(maximum)


--------------2.Finding second largest number in array--------
nums=[52,32,-97,99,3,6,7]
print(max(nums))
n=len(nums)
maximum = nums[0]
for i in range(n):
  if nums[i]> maximum:
    maximum = nums[i]
print(maximum)
second_largest = float('-inf')
for j in range(n):
  if nums[j] > second_largest and nums[j] != maximum:
    second_largest = nums[j]

---optimal----
nums = [1,99,101,98,2,5,3,100,1,1]
n= len(nums)
my_set  = set()
for i in range(0,n):
  my_set.add(nums[i])
  longest = 0
  for num in my_set:
    x=num
    count = 1
    while x+1 in my_set:
      count += 1
      x+=1
    longest = max(longest , count)
print(longest)
    print(second_largest)



------------------3.checking if the array is sorted or not--------
nums=[3,5,6,8,9,10,20]
n=len(nums)
for i in range(0,n-1):
  left=nums[i]
  right=nums[i+1]
if left < right:
  print("array is sorted")
else:
  print("array is not sorted")


--------------4. MOVE ZEROES TO END WHILE PRESERVING THE ORDER--------
nums=[0,1,0,3,12]
n= len(nums)
temp=[]
for i in range(n):
  if nums[i] != 0:
    temp.append(nums[i])
nz = len(temp)
for i in range(0,nz):
  nums[i] = temp[i]
for i in range(nz,n):
  nums[i]=0
print(nums)


---------------5. two sum problem--------
nums=[5,9,1,2,4,15,6,3,4]
target = 7
i = nums[0]
j = nums[i+1]
n=len(nums)
for i in range(0,n-1):
  for j in range(i+1,n):
    if nums[i]+ nums[j] == target:
      print(i,j)
    break

--------------6.Max in sub array--------
---kadanes optimal way---
nums=[-2,1,-3,4,-1,2,1,-5,4]
n=len(nums)
maxi = float("-inf")
total = 0 
for i in range(0,n):
  total += nums[i]
  maxi = max(maxi , total)
  if total < 0:
    total =0
print(maxi)

-----O(N^2)----
nums=[-2,1,-3,4,-1,2,1,-5,4]
n=len(nums)
maxi = float("-inf")
for i in range(0,n):
  total = 0
  for j in range(i,n):
    total += nums[j]
    maxi = max(total , maxi)
print (maxi)


----------BEST TIME TO BUY AND SELL STOCKS -----
prices = [7,1,3,6,9,1]
minimum = prices[0]
n=len(prices)
for i in range(0,n):
  if prices[i] < minimum:
    minimum = prices[i]
    minimum_index= i 
maximum = prices[minimum_index+1]
for j in range(maximum , n):
  if prices[j] > maximum:
    maximum = prices[j]
print(maximum)
------------OPTIMAL-----
prices = [7,1,3,6,9,1]
minimum = prices[0]
profit = 0
for i in range(1,len(prices)):
  if prices[i] < minimum:
    minimum = prices[i]
  profit = max (profit , prices[i]-minimum)
print(profit)
-------------- REARRANGING BASED ON SIGN ---------
nums = [5,10,-3,-1,-10,6]
n=len(nums)
result = [0] * n 
pos , neg = 0,1
for i in range(n):
    if nums[i] > 0 :
        result[pos]=nums[i]
        pos+=2
    else:
        result[neg]=nums[i]
        neg+=2
print (result)
--------------LONGEST CONSEQUITVE SEQUENCE----------
nums = [1,99,101,98,2,5,3,100]
maximum = nums[0]
count = 0
nums.sort()
n = len(nums)
for i in range(n):
    if nums[i] == nums[i-1]+1:
        count += 1
    elif nums[i] == nums[i-1]:
        continue
    else:
        count = 1
    maximum = max(maximum , count)
print(maximum)
-----------------MAJORITY ELEMENT---------------
nums = [1,2,2,2,2,24,2,45,32]

nums.sort()
n = len(nums)
count = 1

if n == 1:
    print(nums[0])

for i in range(n-1):
    if nums[i] == nums[i+1]:
        count += 1
    else:
        count = 1

    if count > n//2:
        print(nums[i])
        break
-----------------PRODUCT OF ARRAY EXCEPT ITSELF---------
nums = [1,2,3,4]
answer =[]
n = len(nums)
for i in range(0,n):
  multiplication = 1
  for j in range(0,n):
    if i == j:
      continue 
    multiplication = multiplication * nums[j]
  answer.append(multiplication)
print(answer)
---------------OPTIMAL-----------
nums = [1,2,3,4]
n = len(nums)
answer = [1]*n
prefix = 1
for i in range(0,n):
  answer[i] = prefix
  prefix *= nums[i]
suffix = 1
for j in range(n-1,-1,-1):
  answer[j] = suffix 
  suffix *= nums[j]
print(answer)
---------------FINDING PIVOT INDEX--------
nums = [1,7,3,6,6,5]
n = len(nums)
for i in range(0,n):
  left = nums[0:i]
  right = nums[i+1:n]
  left_sum = 0
  right_sum = 0
  for x in left:
    left_sum += x
  for x in right:
    right_sum += x
  if left_sum == right_sum:
    print([i]) 
else:
  print(-1)
------OPTIMAL ------
nums = [1,7,3,6,6,5]
n = len(nums)
total = 0 
for i in range(n):
  total += nums[i]
left_sum = 0
for i in range(0,n):
  right_sum = total - left_sum - nums[i]
  if right_sum == left_sum:
    print(i)
  left_sum += nums[i]
