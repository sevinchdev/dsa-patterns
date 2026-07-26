#Write a function that returns the pair whose sum is closest to the target.
def closest_sum(nums, target):
  nums.sort()

  left = 0
  right = len(nums) - 1

  best_pair = None
  best_diff = float('inf')

  while left < right:
    current_sum = nums[left] + nums[right]

    current_diff = abs(current_sum - target)

    if current_diff < best_diff:
      best_diff = current_diff
      best_pair = (nums[left], nums[right])

    if current_sum == target:
      return (nums[left], nums[right])

    elif current_sum < target:
      left += 1

    else:
      right -= 1

  return best_pair

nums = [1,2,4,7,10]
target = 8

print(closest_sum(nums, target))
