from collections import defaultdict, Counter

#Training data
sentences = [
    "I love Python",
    "I love Java",
    "i love coding",
    "I enjoy programming",
    "I like Dance",
    "I like Music",
    "I like coding",
    "coding i like",
    "I code in java",
    "i do DSA in java",
    "I usually like java",
    "Dance i enjoy a lot"
]

#Store learned word relationships
model = defaultdict(Counter)

#Training 
for sentence in sentences:
    words = sentence.lower().split()

    for i in range(len(words) - 1):
        current_words = words[i]
        next_word = words[i + 1]

        model[current_words][next_word] += 1

#Predictions
word = input("Enter a word : ").lower().strip()

if word in model:
    predictions = model[word]

    total = sum(predictions.values())

    print("\n Possible next word :")

    for next_word, count in predictions.most_common():
        probability = (count / total) * 100

        print(f"{next_word}: {probability: .2f}%")

    best_prediction = predictions.most_common(1)[0][0]

    print("\n Predicted next word: ", best_prediction)

else:
    print("No Prediction available.")
