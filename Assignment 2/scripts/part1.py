
# this script analyzes literature

# load files
with open("texts/hamlet.txt", encoding= "utf-8") as file:  #specify encoding in case there's fancy characters
    hamlet = file.read() 

# count number of words, average word length in hamlet
number_words = 0               # initialize variable to count words
sum_word_length = 0            # initialize variable for sum of word length
for word in hamlet.split():    # split to get list of words
    word = word.strip('!?,"')  # strip each word of extras
    number_words = number_words + 1
    sum_word_length = sum_word_length + len(word)

avg_word_length = sum_word_length / number_words  # calculate mean word length
print(avg_word_length)
