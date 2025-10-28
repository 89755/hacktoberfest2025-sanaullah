def reverse_words(sentence):
    words = sentence.split()
    reversed_sentence = ' '.join(reversed(words))
    return reversed_sentence

# Example
text = "Python makes coding enjoyable"
print("Reversed:", reverse_words(text))
