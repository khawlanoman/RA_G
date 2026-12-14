import re
import string
from nltk.stem import PorterStemmer
from stopwords import get_stopwords

class Tokenizer:

    def convert_to_lower(sefl, chunks_list) -> None:
        table = str.maketrans({p: " " for p in string.punctuation if p != "_"})

        stemmer = PorterStemmer()
        stop_words = set(get_stopwords("en"))
        all_tokens = []
        for t in chunks_list:
            # print(type(t))
            clean_text = t.translate(table).lower()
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
            # print(t)

            clean_text = t.text.translate(table)
            remove_upper = re.findall(r'[A-Z][^A-Z]*',clean_text)
            # tokens = remove_upper.split()
            tokens = []
            for k in remove_upper:
                token = k.split()
                tokens.append(token)
            # print(type(tokens))CLEAR
            

            chunk_tokens = []
            seen = set()

            for token in tokens:
                for t in token:
                    parts = t.split("_")
                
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
