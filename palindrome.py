# What is Palindrome?
# A Palindrome is a word, number, or string that reads the same from left to right and right to left.

# 1. Check whether a string is a palindrome
# "madam" → palindrome
# "hello" → not palindrome

s = "madam"

if s == s[::-1]:
    print("polindrome")
else:
    print("Not polindrome")

# 2. Find all palindrome substrings
# "xyzmadamabc" → find ada, madam

s = "xyzmadamabc"

polindrom_words = []

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        word = s[i:j]
        if len(word) > 1 and word == word[::-1]:
            polindrom_words.append(word)
print(polindrom_words)

# 3. Count palindrome substrings
# "xyzmadamabc" → return the number of palindromic substrings.
s = "xyzmadamabc"

polindrom_words = []

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        word = s[i:j]
        if len(word) > 1 and word == word[::-1]:
            polindrom_words.append(word)
print(polindrom_words)
print(len(polindrom_words))

# 4. Find the longest palindrome substring
# "xyzmadamabc" → madam

s = "xyzmadamabc"

polindrom_words = []
l_word = ""

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        word = s[i:j]
        if len(word) > 1 and word == word[::-1]:
            polindrom_words.append(word)

for p in polindrom_words:
    if len(p) > len(l_word):
        l_word = p

print(l_word)


# 5. Find the shortest palindrome substring
# Depending on the rules, for example aa in "aabc".
s = "xyzmadamaabc"

polindrom_words = []
l_word = None

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        word = s[i:j]

        if len(word) > 1 and word == word[::-1]:
            polindrom_words.append(word)

for p in polindrom_words:
    if l_word is None or len(p) < len(l_word):
        l_word = p

print(l_word)

# 6. Count only palindromes of a particular length
# Example: count only palindromes of length 3.
s = "xyzmadamabc"

polindrom_words = []

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        word = s[i:j]
        if len(word) > 3 and word == word[::-1]:
            polindrom_words.append(word)
print(polindrom_words)

# 7. Count unique palindrome substrings
# If the same palindrome occurs multiple times, count it only once.

s = "xyzmadamaba"

polindrom_words = []

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        word = s[i:j]
        if len(word) > 1 and word == word[::-1]:
                polindrom_words.append(word)
print(polindrom_words)

# 8. Print the palindrome substrings instead of counting them
# Instead of returning 4, print the actual palindromes.
s = "xyzmadamabc"

polindrom_words = []

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        word = s[i:j]
        if len(word) > 1 and word == word[::-1]:
            polindrom_words.append(word)
print(polindrom_words)

# 9. Find palindromic words in a sentence
# "madam is a civic person" → madam, civic

s = "madam is a civic person"

list_words = s.split(" ")
words = []

for i in list_words:
    if len(i) > 1 and i == i[::-1]:
        words.append(i)
        
print(words)

# 10. Solve without using [::-1]
# They may test whether you understand the actual palindrome logic rather than Python slicing.
s = "xyzmadamabc"

polindrom_words = []

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        word = s[i:j]

        if len(word) > 1 and word == "".join(reversed(word)):
            polindrom_words.append(word)

print(polindrom_words)
