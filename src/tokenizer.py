import re

class Tokenizer:

    def convert_to_lower(sefl, chunks_list) -> None:
        all_lower_chunks = []
        for chunk in chunks_list:
            if chunk.text:
                chunk_text = chunk.text.lower()
                all_lower_chunks.append(chunk_text)
        return all_lower_chunks

    def remove_punctuate(self, list_chunks) -> None:
        all_clean_chunks = []
        for c in list_chunks:
            clean_chunk = re.sub(r'[^\w\s]','', c)
            all_clean_chunks.append(clean_chunk)
        return all_clean_chunks


    def create_list_tokens(self, list_chunks) -> None:
        all_tokens = []
        for l in list_chunks:
            tokens = l.split()
            all_tokens.append(tokens)
        return all_tokens

    def convert_to_lower_question(self, list_questions) -> None:
        all_questions_lower = []
        for l in list_questions:
            list_q = l.values()
            for i in list_q:
                for k in i:
                    question = k['question'].lower()
                    all_questions_lower.append(question)
        return (all_questions_lower)