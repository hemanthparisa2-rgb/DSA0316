from transformers import MarianMTModel, MarianTokenizer

# Load translation model
model_name = "Helsinki-NLP/opus-mt-en-fr"

tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name)

# Input text
text = "Artificial intelligence is transforming the world."

# Tokenize input
inputs = tokenizer(text, return_tensors="pt", padding=True)

# Generate translation
translated = model.generate(**inputs)

# Decode output
french_text = tokenizer.decode(translated[0], skip_special_tokens=True)

print("English:", text)
print("French:", french_text)
