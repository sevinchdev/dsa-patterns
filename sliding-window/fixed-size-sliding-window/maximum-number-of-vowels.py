# Given a string s and an integer k, return the maximum 
# number of vowels in any substring of length k.

# Time: O(n)
# Space: O(1)
def maximum_number_of_vowels(s, k):
  vowels = {'a', 'e','i', 'o','u'}

  current_vowels = 0

  for i in range(k):
    if s[i] in vowels:
      current_vowels += 1

  max_vowels = current_vowels

  left = 0
  for right in range(k, len(s)):
    if s[left] in vowels:
      current_vowels -= 1

    if s[right] in vowels:
      current_vowels += 1

    left += 1

    max_vowels = max(max_vowels, current_vowels)

  return max_vowels

s = "abciiidef"
k = 3
print(maximum_number_of_vowels(s, k))



  

