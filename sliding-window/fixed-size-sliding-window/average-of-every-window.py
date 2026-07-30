# Given an integer array and an integer k, return a list containing the average 
# of every contiguous subarray of size k.

# Time: O(n)
# Space: O(n)
def average_of_every_window(nums, k):

  averages = []

  window_sum = sum(nums[:k])
  
  averages.append(window_sum / k)

  left = 0
  for right in range(k, len(nums)):
    window_sum -= nums[left]
    window_sum += nums[right]

    averages.append(window_sum / k)

    left += 1

  return averages

nums = [1, 3, 2, 6, -1, 4, 1, 8, 2]
k = 5
print(average_of_every_window(nums, k))
