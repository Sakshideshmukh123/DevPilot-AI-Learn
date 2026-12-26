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

# Sentence generation

word = input("Enter starting word: ").lower().strip()

generated_words = [word]

for i in range(10):

    if word not in model:
        break

    next_word = model[word].most_common(1)[0][0]

    generated_words.append(next_word)

    word = next_word

print("Generated sentence:", " ".join(generated_words))