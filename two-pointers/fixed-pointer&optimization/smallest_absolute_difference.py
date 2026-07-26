# Return the smallest absolute difference between any pair.
def smallest_absolute_difference(nums):
  nums.sort()
  smallest_diff = float('inf')

  for i in range(len(nums) - 1):
    current_diff = nums[i + 1] - nums[i]

    if current_diff < smallest_diff:
      smallest_diff = current_diff

    return smallest_diff
  

nums = [1,3,6,10]
print(smallest_absolute_difference(nums))