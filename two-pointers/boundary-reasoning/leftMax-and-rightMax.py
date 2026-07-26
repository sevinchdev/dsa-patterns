# For every position, calculate
# ```
# min(left_max, right_max)
# ```
# without subtracting the current height.

# Time: O(n)
# Space: O(n)
def leftMax_rightMax(nums):
  n = len(nums) 

  left_max = [0] * n
  right_max = [0] * n

  left_max[0] = nums[0]
  for i in range(1,n):
    left_max[i] = max(left_max[i - 1], nums[i])

  right_max[n-1] = nums[n-1]
  for i in range(n - 2, -1, -1):
    right_max[i] = max(right_max[i + 1], nums[i])

  result = []

  for i in range(n):
    result.append(min(left_max[i], right_max[i]))

  return result

print(leftMax_rightMax([4,2,0,3,2,5]))