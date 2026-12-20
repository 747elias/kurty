print("Hi, I'm Kurty your personal flashcard assistant")
voci_front = []
voci_back = []
input_first = 0
input_second = 0
knew_it = 0
adding1 = 0
adding2 = 0
word_check = 0
i = 0
right_word = 0

print("Please enter your vocabulary.")
print("You always need to enter two words. The first word will be on the front page of the flashcard and the second one on the back. When you want to stop, enter exit as the first and second word")

while True:
    input_first = input("First word: ")
    input_second = input("Definition: ")
    if input_first == "exit" and input_second == "exit":
        break
    else:
        voci_front.append(input_first)
        voci_back.append(input_second)

print("Great, now we will start learning!")
print("You will see the front side of the flashcard. After you press Enter, the back will be revealed and then you can press 1 or 2. Please press 1 if you didn't knew the word and press 2 if you knew it ")



while voci_front:
    print("Front word: ", voci_front[i])

    input("Press Enter to continue...")

    print("Definition: ", voci_back[i])
    right_word = voci_front[i]

    knew_it = int(
        input("Please enter 1 if you didn't know the word and 2 if you knew it: ")
    )

    if knew_it == 1:
        print("No problem the word was added ad the end.")

        while word_check != right_word:

            word_check = input("Please enter the Definition so you learn it: ")

            if word_check == right_word:
                adding1 = voci_front.pop(i)
                voci_front.append(adding1)
                adding2 = voci_back.pop(i)
                voci_back.append(adding2)

    if knew_it == 2:
        del voci_front[i]
        del voci_back[i]
        print("Nice!")

print("Finished, great job!")
print(voci_front)
print(voci_back)