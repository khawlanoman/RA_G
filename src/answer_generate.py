
class Answer_generate():
    
    def create_prompt(self, question, texts ) -> None:
    
        text_list = ""
        for ind, t in enumerate(texts):
            text_list+=f"[chunk {ind}] {t}"

        full_prompt = f"""You are a helpful assistant answering questions
            about the vLLM codebase.

            Answer the question using ONLY the provided context.

            If the context does not contain enough information,
            say that you cannot find the answer in the provided context.

            Contexts:
                {text_list}
            question:
                {question}
        """
        print("prompt:",full_prompt)
        return full_prompt
    