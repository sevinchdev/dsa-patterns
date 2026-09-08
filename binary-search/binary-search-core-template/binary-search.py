# Given a sorted array of integers nums and an integer target, 
# return the index of target. If it does not exist, return -1.
# Time: O(logn)
# Space: O(1)

def binary_search(nums, target):
  left = 0
  right = len(nums) - 1

  while left <= right:

    mid = left + (right - left) // 2

    if nums[mid] == target:
      return mid
    
    elif nums[mid] < target:
      left = mid + 1

    else:
      right = mid - 1

  return -1

nums = [1, 3, 5, 6]
target = 5
print(binary_search(nums, target))