
from deep_translator import GoogleTranslator

words = input("単語を貼り付けてください: ")

word_list = words.split()

dictionary = {}

for word in word_list:

    meaning = GoogleTranslator(
        source="en",
        target="ja"
    ).translate(word)

    dictionary[word] = meaning
import random
voca = []
for word in dictionary:
    print(ranbdom.sample(voca))
    print(dictionary[word])
    print()


score = 0

wrong_words = []

for word in dictionary:

    answer = input(f"{word}の意味は?")

    if answer == dictionary[word]:
        print("Correct!")
        score += 1



    else:

        print("Incorrect")
        print("正解:", dictionary[word])

        wrong_words.append(word)

print("Score:", score, "/", len(dictionary))

print("\n間違えた単語")

for word in wrong_words:
    print(word, "=", dictionary[word])

#翻訳と意味とクイズ,本当のやつ,改良版3
