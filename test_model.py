from transformers import AutoTokenizer, AutoModelForCausalLM

tokenize = AutoTokenizer.from_pretrained("Qwen/Qwen3-0.6B")

tokens_id = tokenize("my name is khawla noman , what is my lastname?",return_trensors="pt")

model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-0.6B")

print(tokens_id, model)