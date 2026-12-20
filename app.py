print(r"""
 _  ___   _ ____  _______   __
| |/ / | | |  _ \|_   _\ \ / /
| ' /| | | | |_) | | |  \ V / 
| . \| |_| |  _ <  | |   | |  
|_|\_\\___/|_| \_\ |_|   |_|  
""")
print("Hi, I'm Kurty your personal flashcard assistant!")
voci_front = []
voci_back = []
input_first = 0
input_second = 0
knew_it = 0
adding1 = 0
adding2 = 0
word_check = 0
right_word = 0
learned = 0

had_wrong = 0
had_first_try_right = 0
had_wrong_list = []
q = 0

mode = 0
answer = 0

print("Please enter your vocabulary/flashcards.")
print("You always need to enter two words. The first word will be on the front page of the flashcard and the second one on the back.")
print("When you want to stop just enter nothing.")

while True:
    input_first = input("First word: ")
    if input_first == "":
        break
    input_second = input("Definition: ")
    voci_front.append(input_first)
    voci_back.append(input_second)

print("Great, now we will start learning!")
print("Flashcard mode (0) or writing mode (1)")
mode = input("")

if mode == "0":
    print("You will see the front side of the flashcard. After you press Enter, the back will be revealed and then you can press 1 or 2. Please press 1 if you didn't know the word and press 2 if you knew it")

    while voci_front:
        word_check = ""
        print("Front word: ", voci_front[0])

        input("Press Enter to continue...")

        print("Definition: ", voci_back[0])
        right_word = voci_back[0]

        knew_it = input("Please enter 1 if you didn't know the word and 2 if you knew it: ")

        if knew_it == "1":
            print("No problem.")
            had_wrong = had_wrong + 1

            had_wrong_list.append(right_word)

            while word_check != right_word:

                word_check = input("Please enter the Definition so you learn it: ")

                if word_check == right_word:
                    adding1 = voci_front.pop(0)
                    voci_front.append(adding1)
                    adding2 = voci_back.pop(0)
                    voci_back.append(adding2)
                    print("Right")

        if knew_it == "2":
            if voci_back[0] in had_wrong_list:
                q = 1
            else:
                had_first_try_right = had_first_try_right + 1

            del voci_front[0]
            del voci_back[0]
            print("Nice!")
            learned = learned + 1

    print("Finished, great job! You learned", learned, "words!")
    print("Stats:")
    print("You had", had_wrong, "words wrong!")
    print("You did ", had_first_try_right, "words first try right!")

if mode == "1":
    while voci_front:
        word_check = ""
        print("Front word: ", voci_front[0])

        answer = input("Enter the Defenition: ")

        if answer == voci_back[0]:
             if voci_back[0] in had_wrong_list:
                q = 1
             else:
                had_first_try_right = had_first_try_right + 1
             del voci_front[0]
             del voci_back[0]
             print("Nice!")
             learned = learned + 1
        else:
            right_word = voci_back[0]
            print("No problem.")
            had_wrong = had_wrong + 1
            had_wrong_list.append(right_word)
            while word_check != right_word:

                word_check = input("Please enter the Definition: ")

                if word_check == right_word:
                    adding1 = voci_front.pop(0)
                    voci_front.append(adding1)
                    adding2 = voci_back.pop(0)
                    voci_back.append(adding2)
                    print("Right")


    print("Finished, great job! You learned", learned, "words!")
    print("Stats:")
    print("You had", had_wrong, "words wrong!")
    print("You did ", had_first_try_right, "words first try right!")

print("If I could help you, please consider starring my maker repo at https://github.com/747elias/kurty")
