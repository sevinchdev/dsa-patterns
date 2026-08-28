# Given an integer array, find the length of the longest 
# contiguous subarray containing at most two distinct values.
# Time: O(n)
# Space: O(1)
def at_most_2_distinct_chars(nums):
  left = 0 
  max_len = 0
  frequency_map = {}

  for right in range(len(nums)):

    frequency_map[nums[right]] = frequency_map.get(nums[right], 0) + 1

    while len(frequency_map) > 2:

      frequency_map[nums[left]] -= 1

      if frequency_map[nums[left]] == 0:
        del frequency_map[nums[left]]

      left += 1

    max_len = max(max_len, right - left + 1)

  return max_len

nums = [1, 2, 1, 2, 3]
print(at_most_2_distinct_chars(nums))