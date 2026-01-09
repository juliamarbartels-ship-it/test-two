
# this script analyzes literature

# specify which text to load
text_name = "jenseits_von_gut_und_boese"

# load files
with open(f"texts/{text_name}.txt", encoding= "utf-8") as file:  #specify encoding in case there's fancy characters
    text = file.read() 

# count number of words, average word length in hamlet
number_words = 0               # initialize variable to count words
sum_word_length = 0            # initialize variable for sum of word length
for word in text.split():    # split to get list of words
    word = word.strip('!?,"')  # strip each word of extras
    number_words = number_words + 1
    sum_word_length = sum_word_length + len(word)

avg_word_length = sum_word_length / number_words  # calculate mean word length
print(f"The mean length of words in {text_name} is {avg_word_length}!")
