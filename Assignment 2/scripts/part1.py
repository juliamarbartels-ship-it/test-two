
# This script analyzes text files by computing the word count and the average length of words in them.
# It then saves them into a csv file.

# 1. Create a list of text file names 
text_names = ["hamlet", "beyond_good_and_evil", "jenseits_von_gut_und_boese"]

# 2. Prepare a csv file for results
# this is done outside the loop to override (using 'w') previously saved text in the file
with open("results.csv", "w", encoding= "utf-8") as file: 
    file.write("Text, Word Count, Mean Word Length \n")

# 3. Loop over each text in the list and analyze it
for text_name in text_names:

    # 3.1 load current text
    with open(f"texts/{text_name}.txt", encoding= "utf-8") as file:  #specify encoding in case there's fancy characters
        text = file.read()

    # 3.2 count number of words, sum of word length in text
    number_words = 0               # initialize variable to count words
    sum_word_length = 0            # initialize variable for sum of word length (to later calculate average)
    for word in text.split():      # loop over each word in the text. split to get list of words
        word = word.strip('!?,.:;"&()/')  # strip each word of extras so word length is accurate
        number_words = number_words + 1                  # update counting variable to count words
        sum_word_length = sum_word_length + len(word)    # update sum variable to count sum of word length

    # 3.3 calculate average word length in text and print results
    avg_word_length = sum_word_length / number_words            # calculate using variables computed in loop
    clean_text_name = text_name.replace("_", " ").capitalize()  # make the text name pretty for printing!
    # print result
    print(f'The text "{clean_text_name}" has {number_words} words and a mean word length of {avg_word_length}!')  

    # 3.4 save results into our csv file
    with open("results.csv", "a", encoding= "utf-8") as file:   # append to existing file
        file.write(f"{clean_text_name}, {number_words}, {avg_word_length}\n")

