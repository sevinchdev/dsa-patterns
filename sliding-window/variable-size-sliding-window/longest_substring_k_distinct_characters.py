# Given a string s and an integer k, find the length of the longest 
# substring containing at most k distinct characters.
# Time : O(n)
# Space : O(k) -> at most k distinct characters 

def longest_substring_k_distinct_characters(s, k):
  left = 0
  max_len = 0
  frequency_map = {}

  for right in range(len(s)):

    frequency_map[s[right]] = frequency_map.get(s[right], 0) + 1

    while len(frequency_map) > k:

      frequency_map[s[left]] -= 1

      if frequency_map[s[left]] == 0:
        del frequency_map[s[left]]

      left += 1

    max_len = max(max_len, right - left + 1)

  return max_len

s = "eceba"
k = 2
print(longest_substring_k_distinct_characters(s,k))

    

