# Given an integer array and an integer k, return the largest product 
# of any contiguous subarray of size k.

# Time: O(n)
# Space: O(1)
def largest_product(nums, k):

  window_product = 1
  for i in range(k):
    window_product *= nums[i]

  max_product = window_product

  left = 0
  for right in range(k, len(nums)):
    window_product //= nums[left]
    window_product *= nums[right]

    max_product = max(max_product, window_product)

    left += 1

  return max_product

nums = [1, 3, 2, 5, 4]
k = 2
print(largest_product(nums, k))