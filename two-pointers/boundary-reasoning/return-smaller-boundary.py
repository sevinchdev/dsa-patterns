# Given heights, return the **smaller boundary** between the first and last bars.

def smaller_boundary(nums):
  left = 0 
  right = len(nums) - 1

  return min(nums[left], nums[right])

print(smaller_boundary([5,2,7]))
