import re
import string
from nltk.stem import PorterStemmer
from stopwords import get_stopwords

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
                print("k:",l)
                tokens = l.split()
                all_tokens.append(tokens)
                
        return all_tokens
    
    def remove_stop_words(self, list_tokens) -> None:
        list_clean = []
        # print(list_clean)
        stop_words = {"the", "a", "an", "in", "on", "at",
                "is", "are", "was", "were", "that","as",
                "this", "of", "to", "and", "or", "for",
                "@","#","_","," , "{}","(",")", "[]",
                "<", ">","=",".", '"',"()","'","+"
                }
        for k in list_tokens:
            for word in k:
                
                if word not in stop_words:
                    list_clean.append(word)
        return(list_clean)

    def remove_duplicate(self, list_tokens) -> None:
        new_list = list(set(list_tokens))
        # print(new_list)
        return new_list


    def convert_to_lower_question(self, list_questions) -> None:
        all_questions_lower = []
        for l in list_questions:
            list_q = l.values()
            for i in list_q:
                for k in i:
                    question = k['question'].lower()
                    all_questions_lower.append(question)
        return (all_questions_lower)



    def lower_duplicate_stop_words(self, list_tokens) -> list[list[str]]:
        table = str.maketrans({p: " " for p in string.punctuation if p != "_"})

        stemmer = PorterStemmer()
        stop_words = set(get_stopwords("en"))

        all_tokens = []

        for t in list_tokens:
            # print(type(t))
            clean_text = t.text.translate(table).lower()
            tokens = clean_text.split()

            chunk_tokens = []
            seen = set()

            for token in tokens:
                parts = token.split("_")
    
                for part in parts:
                    if not part or part in stop_words:
                        continue

                    stem = stemmer.stem(part)

                    if stem not in seen:
                        chunk_tokens.append(stem)
                        seen.add(stem)
            
            all_tokens.append(chunk_tokens)
        # print(all_tokens)
        return all_tokens
