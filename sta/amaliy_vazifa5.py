def reverse_words(text):

    words = text.split()

    return " ".join(reversed(words))


print(reverse_words("the sky is blue"))     
print(reverse_words("  hello world!  "))      
print(reverse_words("a good   example"))