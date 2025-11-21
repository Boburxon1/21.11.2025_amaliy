def vowels(word):
    
    vowel_letters = "aeiou"
    count = 0
    for ch in word.lower():
        if ch in vowel_letters:
            count += 1
    return count

def consonants(word):
    
    consonant_letters = "bcdfghjklmnpqrstvwxyz"
    count = 0
    for ch in word.lower():  
        if ch in consonant_letters:
            count += 1
    return count


print(vowels('Jameel SAEB')) 
print(consonants('He|\\o mY Fr*end'))
print(consonants("Smithsonian"))  
print(vowels("Smithsonian"))