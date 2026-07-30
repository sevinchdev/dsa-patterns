# Given an integer array and an integer k, return the maximum number 
# of even numbers present in any window of size k.

def maximum_even_numbers(nums, k):

  count_even = 0
  for i in range(k):
    if nums[i] % 2 == 0:
      count_even += 1

  max_even = count_even

  left = 0
  for right in range(k, len(nums)):
    if nums[left] % 2 == 0:
      count_even -= 1

    if nums[right] % 2 == 0:
      count_even += 1

    max_even = max(max_even, count_even)

    left += 1

  return max_even

nums = [2, 4, 1, 6, 8, 3]
k = 3
print(maximum_even_numbers(nums, k ))
