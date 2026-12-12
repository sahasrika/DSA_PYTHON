-----------BST ITERATIVE--------
nums = [2,4,6,7,9,11,18,19]
n= len(nums)
def binarysearch (nums,target):
  low = 0
  high = n-1
  while low < high:
    mid = (low+high)//2
    if nums[mid]==target:
      print(mid)
    elif nums[mid]<target:
      low = mid+1
    else:
      high = mid-1
  print(-1)
-----------BST RECURSIVE---------
def binarysearch(nums,low,high):
  if low > high:
    return -1 
   mid = (low+high)//2:
  if nums[mid]==target:
    return mid 
  elif nums[mid]<target:
    return binarysearch(nums,mid+1,high)
  else:
    return binarysearch(nums,low,mid+1)
    
