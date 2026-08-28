#Given an array of positive integers and an integer k, find the length 
# of the longest contiguous subarray whose sum is at most k.

def longest_subarray(nums, k):
  left = 0

  window_sum = 0
  max_length = 0

  for right in range(len(nums)):

    window_sum += nums[right]

    while window_sum > k:

      window_sum -= nums[left]
      left += 1

    max_length = max(max_length, right - left + 1)

  return max_length

nums = [2, 1, 5, 1, 3, 2]
k = 7
print(longest_subarray(nums, k))
