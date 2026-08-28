# Given a string s and an integer k, you may replace at most k characters. 
# Return the length of the longest substring that can be transformed into 
# a substring containing only one repeated character.
# Time : O(n)
# Space: O(1) because there are 26 English letters and maximum space can be O(26) which is equal to O(1)
def longest_repeating_character_replacement(s,k):
  left = 0
  max_len = 0
  max_frequency = 0
  frequency_map = {}

  for right in range(len(s)):

    frequency_map[s[right]] = frequency_map.get(s[right], 0) + 1

    max_frequency = max(max_frequency, frequency_map[s[right]])

    while right - left + 1 - max_frequency > k:

      frequency_map[s[left]] -= 1

      if frequency_map[s[left]] == 0:
        del frequency_map[s[left]]

      left += 1

    max_len = max(max_len, right - left + 1)

  return max_len

s = "AABABBA"
k = 1

print(longest_repeating_character_replacement(s, k))

