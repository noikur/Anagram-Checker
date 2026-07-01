

scramble = "ewhld lorol pajpfiahfpaf[af oafbiafbapfba] foapdabi"
index = "i love football"

letters = list(scramble)
cWord = []
mWord = []


for char in index:
    if char in letters:
        cWord.append(char)
        letters.remove(char)
    else:
        mWord.append(char)
            
print("Found:", "".join(cWord))
print("Missing:", "".join(mWord))
