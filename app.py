print("Hi, I'm Kurty your personal flashcard assistant")
voci = []

print("Please enter your vocabulary.")
print("You always need to enter two words. The first word will be on the front page of the flashcard and the second one on the back. When you want to stop, enter exit as the first and second word")

while True:
    input_first = input("First word: ")
    input_second = input("Definition: ")
    if input_first == exit and input_second == exit:
        break
    else:
    voci.append(input_first)
    voci.append(input_second)

