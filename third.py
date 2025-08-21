# Check Anagram
def is_anagram(s1, s2):
    s1 = s1.replace(" ", "").lower()
    s2 = s2.replace(" ", "").lower()
    return sorted(s1) == sorted(s2)
word1 = input("first anagram: ")
word2 = input("second anagram: ")
if is_anagram(word1, word2):
    print("Yes, they are anagrams")
else:
    print("No, they are not anagrams")
