#count_vowels(text): count the vowels.

def count_vow(text):
    count = 0
    for ch in text:
        if ch in "aeiou":
            count+=1
    return count

word = input("Enter some text: ")
print(count_vow(word))