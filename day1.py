from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")
output = generator("artificial intelligence will",max_length=40)
print(output[0]['generated_text'])