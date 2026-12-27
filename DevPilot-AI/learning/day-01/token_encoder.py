
# Create vocabulary

vocabulary = {
    "i": 0,
    "love": 1,
    "python": 2,
    "java": 3,
    "coding": 4,
    "<UNK>": 5
}

# Accept user input

text = input("Enter a sentence: ")

# Tokenization

tokens = text.lower().split()

# Encoding

token_ids = []

for token in tokens:

    token_id = vocabulary.get(token, vocabulary["<UNK>"])

    token_ids.append(token_id)

print("Tokens:", tokens)

print("Token IDs:", token_ids)

# Create reverse vocabulary

reverse_vocabulary = {
    value: key for key, value in vocabulary.items()
}

# Decoding

decoded_tokens = []

for token_id in token_ids:

    decoded_tokens.append(reverse_vocabulary[token_id])

decoded_text = " ".join(decoded_tokens)

print("Decoded text:", decoded_text)
