# Given an integer array and an integer k, find the maximum sum among all 
# contiguous subarrays of size k.
# Time: O(n)
# Space: O(1)
def maximum_sum_of_size_k(nums, k):
  window_sum = 0

  window_sum = sum(nums[:k])
  max_sum = window_sum

  left = 0

  for right in range(k, len(nums)):
    window_sum -= nums[left]
    window_sum += nums[right]

    left += 1

    max_sum = max(max_sum, window_sum)

  return max_sum

nums = [2, 1, 5, 1, 3, 2]
k = 3
print(maximum_sum_of_size_k(nums, k))

  