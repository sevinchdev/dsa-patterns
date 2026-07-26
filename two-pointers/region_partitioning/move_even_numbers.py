# Move all even numbers to the beginning of the array.

# Odd numbers may appear in any order.

# Time: O(n)
# Space: O(1)
def move_even_numbers(nums):
  left = 0
  right = len(nums) - 1

  while left < right:

    if nums[left] %2 == 0:
      left += 1

    elif nums[right] %2 == 1:
      right -= 1

    else:
      nums[left], nums[right] = nums[right], nums[left]
      left += 1
      right -= 1

  return nums

nums = [3,8,5,2,6,1]
print(move_even_numbers(nums))
