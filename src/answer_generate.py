
class Answer_generate():
    
    
    def create_prompt(self, question, texts) -> str:

        text_list = ""

        for ind, t in enumerate(texts, start=1):
            text_list += f"\n--- CHUNK {ind} ---\n{t}\n"

        full_prompt = f"""You are a technical assistant specialized in the vLLM codebase.
    Your task is to answer the question using only the provided context.

    Rules:
    1. Use only information found in the context.
    2. Do not invent information or use outside knowledge.
    3. Give a direct, concise, and accurate answer.
    4. If the context does not contain the answer, respond exactly:
    I cannot find the answer in the provided context.
    5. Answer only the question asked.
    6. Do not include an introduction, conclusion, or explanation about your answer.
    7. Do not write labels such as "Answer:", "Response:", or "Here is the answer:".
    8. Return your answer as a single plain-text paragraph.
    9. Do not use line breaks, bullet points, numbered lists, or Markdown formatting.
    10. Start directly with the answer.

    CONTEXT:
    {text_list}

    QUESTION:
    {question}

    answer: 
    """

        return full_prompt

    
    def generate_answer(self, prompt) -> None:
        from transformers import AutoTokenizer, AutoModelForCausalLM
        tokenize = AutoTokenizer.from_pretrained("Qwen/Qwen3-0.6B")
        model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-0.6B")

        inputs = tokenize(prompt, return_tensors="pt")

        outputs = model.generate(
            **inputs,
            max_new_tokens=100,
            do_sample=False
        )

        # print(model.generation_config)
        answer = tokenize.decode(outputs[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)

        # print(answer)
        return answer
    