# Given an array of positive integers and a target, return the minimum 
# length of a contiguous subarray whose sum is at least target.
# Time : O(n)
# Space: O(1)
def miminum_size_subarray_sum(nums, target):
  left = 0
  min_len = float('inf')

  window_sum = 0

  for right in range(len(nums)):

    window_sum += nums[right]

    while window_sum >= target:
      min_len = min(min_len, right - left + 1)

      window_sum -= nums[left]
      left += 1

  if min_len == float('inf'):
    return 0
  else:
    return min_len

nums = [2, 3, 1, 2, 4, 3]
target = 7
print(miminum_size_subarray_sum(nums, target))