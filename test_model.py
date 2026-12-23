import fire
from tqdm import tqdm
# from transformers import AutoTokenizer, AutoModelForCausalLM

# tokenize = AutoTokenizer.from_pretrained("Qwen/Qwen3-0.6B")

# model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-0.6B")

# prompt = """
# You are a helpful assistant.
# Answer the question in one short paragraph.
# Do not repeat the question or the word Answer.

# Question: What is Python?

# """
# inputs = tokenize(prompt, return_tensors="pt")


# outputs = model.generate(
#     **inputs,
#     max_new_tokens=30,
#     do_sample=False
# )

# answer = tokenize.decode(outputs[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)

# print(answer)


# def hi(name, age=22):
#     return(f"hello {name} {age} :)")

if __name__ == "__main__":
    for i in tqdm(range(10)):
        l =  i
    print(l)

    # fire.Fire()