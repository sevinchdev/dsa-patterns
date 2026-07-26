# Return the triplet whose sum is closest to the target.

# Do **not** return every triplet.

def Triplet_sum(nums, target):
  nums.sort()

  best_diff = float('inf')
  best_triplet = None

  for i in range(len(nums) - 2):
    left = i + 1
    right = len(nums) - 1

    while left < right:
      current_sum = nums[i] + nums[left] + nums[right]
      current_diff = abs(current_sum - target)

      if current_diff < best_diff:
        best_diff = current_diff
        best_triplet = (nums[i], nums[left], nums[right])

      if current_sum == target:
        return best_triplet
      elif current_sum < target:
        left += 1
      else:
        right -= 1

  return best_triplet

nums = [-1,2,1,-4]
target = 1
print(Triplet_sum(nums, target))
