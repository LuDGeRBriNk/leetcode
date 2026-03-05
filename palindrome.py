# The Task: Write a Palindrome detector that returns true if a string is a palindrome and false otherwise

def is_palindrome(word):
    clean_word = "".join(a.lower() for a in word if a.isalnum())  # Sanitates the word, stripping spaces and punctuation while making everything lowercase.
    
    p_left = 0
    p_right = len(clean_word) -1  # last index

    while p_left <= p_right:

        if clean_word[p_left] != clean_word[p_right]:
            return False
        p_left += 1
        p_right -= 1
    return True


# The Task: Write a function shout_palindromes(word_list) using a List Comprehension.
def shout_palindrome(word_list):
    return [word.upper() for word in word_list if is_palindrome(word)]


# The Task: Write a function palindrome_lengths(word_list) that returns a dictionary where the key is the palindrome and the value is its length.
def palindrome_lengths(word_list):
    return {word: len(word) for word in word_list if is_palindrome(word)}



###### TESTING Single Palindrome #####
word = "socorrammesubinoonibusemmarrocoS"
print(is_palindrome(word))


###### TESTING Multiple Palindromes Shout #####
word2 = "celeiram"
word3 = "ovo"
wordlist = [word, word2, word3]
print(shout_palindrome(wordlist))


###### TESTING palindrome_lengths #####
print(palindrome_lengths(wordlist))