# Given a sorted array and a target, return the index if the target exists. 
# Otherwise, return the index where it would be inserted.
# Time : O(logn)
# Space: O(1)

def search_insert_position(nums, target):
  left = 0
  right = len(nums) - 1

  while left <= right:
    mid = (left + right) //2

    if nums[mid] == target:
      return mid

    if nums[mid] > target:
      right = mid - 1
    else:
      left = mid + 1

  return left

nums = [1, 3, 5, 6]
target = 2

print(search_insert_position(nums, target))