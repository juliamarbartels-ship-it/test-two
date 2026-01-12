
# This script analyzes specified text files for the total number of unique words, frequency of each unique word, and frequency of unique letters.

# 0. import packages
import json

# 1. Create a list of text file names 
text_names = ["hamlet", "beyond_good_and_evil", "jenseits_von_gut_und_boese"]

# 2. Loop over each text in the list and analyze it
for text_name in text_names:

    # 2.1 open file
    with open(f"texts/{text_name}.txt", encoding= "utf-8") as file:  #specify encoding in case there's fancy characters
        text = file.read()
        text = text.lower()     # lowercase everything to avoid overcounting duplicates

    # 2.2 loop over words to count unique words, 2.3 count frequency per word
    unique_words = set()                  # initialize empty set to count unique words
    words_dict = {}                       # initialize dictionary of words to count frequency per unique word (key = word, value = count)
    for word in text.split():             # loop over each word, split to get list of words
        word = word.strip('!?,.:;"&()/')  # strip to avoid overcounting words
        unique_words.add(word)            # add word to unique set. since it's a set, will not add duplicates

        # assign unique words, frequencies to dictionary
        if word in words_dict:
            words_dict[word] += 1        # if previously in dictionary, add 1 count
        else: 
            words_dict[word] = 1         # if not previously in it, add it

   # count unique words (set)
    number_unique_words = len(unique_words)

    # 2.4 create filtered dictionary with words appearing >= 10 times
    words_dict_filtered = {}                               # initialize dictionary
    for word in words_dict:
        if words_dict[word] >= 10:                         # if word appears >= 10 times
            words_dict_filtered[word] = words_dict[word]   # add previous mapping to new dictionary (else nothing)

    # 2.5 analyze letter frequencies
    letter_frequencies = {}       # create dictionary, key = letter, value = count
    for letter in text:           # since we're not splitting, will take each letter separately
        if letter.isalpha():      # only for actual letters
            if letter in letter_frequencies:
                letter_frequencies[letter] += 1 
            else:
                letter_frequencies[letter] = 1 
    
    # 3. print results for example word, letter 
    clean_text_name = text_name.replace("_", " ").capitalize()  # make the text name pretty for printing!
    print(f"The text {clean_text_name} has {number_unique_words} unique words.")    # find and print number of unique words
    print(f'In the text {clean_text_name}, the word "the" appears {words_dict["the"]} times')   # print number of mentions of an example word
    print(f'In {clean_text_name}, the letter frequency of the letter "s" is {letter_frequencies["s"]}.')
