# Given a sorted array, find the starting and ending position of a target.

def first_last_boundary(nums, target):
  def findBound(leftBiased):
    left = 0
    right = len(nums) - 1
    answer = -1
    while left <= right:
      mid = (left + right) // 2

      if nums[mid] > target:
        right = mid - 1
      elif nums[mid] < target:
        left = mid - 1
      else:
        answer = mid
        if leftBiased:
          right = mid - 1
        else:
          left = mid + 1

    return answer

  return [findBound(True), findBound(False)]

nums = [5,7,7,8,8,10]
target = 8

print(first_last_boundary(nums, target))

