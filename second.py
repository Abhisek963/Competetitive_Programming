def reverse(s):
    return " ".join(s.split()[::-1])
s = "hiiiiii i am a student"
print(reverse(s))

# def reverse_words(s):
#     # split into words, reverse, then join back
#     return " ".join(s.split()[::-1])

# # Example
# s = "hello world from cpp"
# print(reverse_words(s))