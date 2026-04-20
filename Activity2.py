def pelindrome(word):
    length = len(word) - 1
    position = 0
    while position < length:
        if (word[position] != word[length]):
            return False
        position = position + 1
        length = length - 1
    return True

word = ("123123")
if pelindrome(word):
    print("The tuple is pelindrome")
else:
    print("The tuple is not pelindrome")