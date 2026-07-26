# Move all negative numbers to the beginning.

# Positive numbers to the end.
# Time: O(n)
# Space: O(1)

def move_negative_numbers(nums):
  left = 0
  right = len(nums) - 1

  while left < right:

    if nums[left] < 0:
      left += 1

    elif nums[right] >= 0:
      right -= 1

    else:
      nums[left], nums[right] = nums[right], nums[left]
      left += 1
      right -= 1

  return nums

nums = [3,-2,5,-7,4,-1]
print(move_negative_numbers(nums))
