#The task: Write an anagram detector that returns True if two strings are anagrams of each other or False otherwise

def is_anagram(str1, str2):
    def count_letters(string):
        dictionary = {}
        for letter in string:
            if letter in dictionary:
                dictionary[letter] += 1
            else:
                dictionary[letter] = 1
        return dictionary
        

    dict1 = count_letters(str1)
    dict2 = count_letters(str2)

    return dict1 == dict2


###### TESTING #####

word1 = "marielec"
word2 = "celeiram"

print(is_anagram(word1, word2))