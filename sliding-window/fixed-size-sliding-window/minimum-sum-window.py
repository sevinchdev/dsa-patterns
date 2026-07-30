# Given an integer array and an integer k, return the minimum 
# sum among all contiguous subarrays of size k.

# Time: O(n)
# Space: O(1)
def minimum_sum_window(nums, k):

  window_sum = sum(nums[:k])
  min_sum = window_sum

  left = 0
  for right in range(k, len(nums)):
    window_sum -= nums[left]
    window_sum += nums[right]

    left += 1

    min_sum = min(min_sum, window_sum)


  return min_sum

nums = [4, 2, 1, 7, 8, 1, 2]
k = 2
print(minimum_sum_window(nums, k))