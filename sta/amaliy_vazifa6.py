def to_scottish_screaming(text):
    vowels = "aeiouAEIOU"
    result = ""
    for x in text:
        if x in vowels:
            result += "E"
        else:
            result += x
    return result.upper()

print(to_scottish_screaming("hello world"))
print(to_scottish_screaming("Mr. Fox was very naughty"))
print(to_scottish_screaming("Butterflies are beautiful!"))