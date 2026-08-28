# Given a binary array and an integer k, find the longest 
# contiguous subarray containing at most k zeros.
# Time : O(n)
# Space: O(1)
def longest_subarray_with_k_zeroes(nums, k):
  left = 0
  violation_count = 0
  max_len = 0

  for right in range(len(nums)):

    if nums[right] == 0:
      violation_count += 1

    while violation_count > k:

      if nums[left] == 0:
        violation_count -= 1

      left += 1

    max_len = max(max_len, right - left + 1)

  return max_len

nums = [1, 1, 0, 0, 1, 1, 1, 0]
k = 2
print(longest_subarray_with_k_zeroes(nums, k))

    