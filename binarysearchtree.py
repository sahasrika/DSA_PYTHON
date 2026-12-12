-----------BST ITERATIVE--------
nums = [2,4,6,8,10,12,14,16]
def binarysearch(nums,target):
  n = len(nums)
  low = 0
  high = n-1
  while low <= high:
    mid = (low+high)//2
    if nums[mid] == target:
      return mid
    elif nums[mid]<target:
      low = mid + 1
    else:
      high = mid - 1
  print(-1)
print(binarysearch(nums,16))
      
-----------BST RECURSIVE---------
nums = [2,4,6,8,10,12,14,16]
def binarysearch(nums, low , high, target):
  if low > high:
    return -1 
  mid = (low+high)//2
  if nums[mid]==target:
    return mid
  elif nums[mid]<target:
      return binarysearch(nums,mid+1,high,target)
  else:
      return binarysearch(nums,low,mid-1,target)
print(binarysearch(nums,0,len(nums)-1,16))
     
