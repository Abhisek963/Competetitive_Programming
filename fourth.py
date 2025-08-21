# Longest Palindromic Substring
def longest_palindrome(s: str) -> str:
    if not s:
        return ""
    
    start, end = 0, 0  # to track the longest palindrome
    
    def expand_around_center(left, right):
        # expand while characters match
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        # return the palindrome boundaries (without mismatch)
        return left + 1, right - 1
    
    for i in range(len(s)):
        # Odd length palindrome
        l1, r1 = expand_around_center(i, i)
        # Even length palindrome
        l2, r2 = expand_around_center(i, i + 1)
        
        # pick the longer one
        if r1 - l1 > end - start:
            start, end = l1, r1
        if r2 - l2 > end - start:
            start, end = l2, r2
    
    return s[start:end + 1]

# Example
s = input("Enter a string: ")
print("Longest Palindromic Substring:", longest_palindrome(s))
