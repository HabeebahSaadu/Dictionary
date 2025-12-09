# import nltk
# from nltk.corpus import wordnet
# nltk.download("wordnet")

# while True:
#     word = input("Enter the word you wish to check: ")
#     synsets = wordnet.synsets(word)
#     if synsets:
#         print("Meaning: ", synsets[0].definition())
#         print("Example: ", synsets[0].examples())
#     else:
#         print("Word not found")


# import nltk
# from nltk.corpus import wordnet

# # Download WordNet if not already installed
# nltk.download("wordnet")
# # lowercase is better for WordNet lookups
# words = ["HOT", "SCHOOL", "NETWORK"]
# for word in words:
#     print("\n =====","word: " , word.upper(), "=====")
#     synsets = wordnet.synsets(word)

#     if synsets:
#         print("Meaning:", synsets[0].definition())
#         print("Example:", synsets[0].examples())
#     else:
#         print("No synsets found for:", word)

import nltk
from nltk.corpus import wordnet
nltk.download("wordnet")


while True:
    words = input("Enter the word you wish to check: ")
    synsets = wordnet.synsets(words)
    if synsets:
        print("Meaning:", synsets[0].definition())
        print("Example:", synsets[0].examples())
        synonyms = set()
        for x in synsets:
            for lemma in x.lemmas():
                synonyms.add(lemma.name())
        print("synonyms", list(synonyms))

        antonyms = set()
        for x in synsets:
            for lemma in x.lemmas():
                if lemma.antonyms():
                    antonyms.add(lemma.antonyms()[0].name())
        print("antonyms", list(antonyms))
    else:
        print("No synsets found for:", words)


# import nltk
# from nltk.corpus import wordnet

# nltk.download("wordnet")
# words = "HOT"
# synsets = wordnet.synsets(words)
# if synsets:
#     print("Meaning:", synsets[0].definition())
#     print("Example:", synsets[0].examples())
    # antonyms = set()
    # for x in synsets:
    #     for lemma in x.lemmas():
    #         if lemma.antonyms():
    #             antonyms.add(lemma.antonyms()[0].name())
    # print("antonyms", list(antonyms))
# else:
#     print("No synsets found for:", words)