# Given an integer array and an integer k, return the number of 
# negative numbers in every window of size k.

# Time: O(n)
# Space: O(n)
def count_negative_numbers(nums, k):

  negatives = []
  count_negatives = 0
  for i in range(k):
    if nums[i] < 0:
      count_negatives += 1

  negatives.append(count_negatives)

  left = 0
  for right in range(k, len(nums)):
    if nums[left] < 0:
      count_negatives -= 1

    if nums[right] < 0:
      count_negatives += 1

    negatives.append(count_negatives)

    left += 1

  return negatives

nums = [2, -1, -3, 4, -2, 1]
k = 3

print(count_negative_numbers(nums, k))

  
