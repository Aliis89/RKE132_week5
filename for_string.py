text = "Hello" 
""
lenght = len(text)
print(lenght)
""" for letter in text:
    print(letter) """

for letter in range(len(text)-1, -1, -1):
    print(text[letter])