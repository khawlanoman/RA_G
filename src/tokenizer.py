# import re
# import string
# from nltk.stem import PorterStemmer
# from stopwords import get_stopwords

# class Tokenizer:

#     def convert_to_lower(sefl, chunks_list) -> None:
#         table = str.maketrans({p: " " for p in string.punctuation if p != "_"})

#         stemmer = PorterStemmer()
#         stop_words = set(get_stopwords("en"))
#         all_tokens = []
#         for t in chunks_list:
#             # print(type(t))
#             clean_text = t.translate(table).lower()
#             tokens = clean_text.split()
#             chunk_tokens = []
#             seen = set()
#             for token in tokens:
#                 parts = token.split("_")
            
#                 for part in parts:
#                     if not part or part in stop_words:
#                         continue
#                     stem = stemmer.stem(part)
#                     if stem not in seen:
#                         chunk_tokens.append(stem)
#                         seen.add(stem)
#             all_tokens.append(chunk_tokens)
#         # print(all_tokens)
#         return all_tokens

#     def convert_to_lower_question(self, list_questions) -> None:
        
#         all_questions_lower = []
#         for l in list_questions:
#             list_q = l.values()
#             for i in list_q:
#                 for k in i:
#                     question = k['question'].lower()
#                     all_questions_lower.append(question)
#         return (all_questions_lower)


# def lower_duplicate_stop_words(self, list_tokens) -> list[list[str]]:
#         table = str.maketrans({p: " " for p in string.punctuation if p != "_"})

#         stemmer = PorterStemmer()
#         stop_words = set(get_stopwords("en"))

#         all_tokens = []

#         for t in list_tokens:
#             # print(type(t))
#             clean_text = t.text.translate(table).lower()
#             tokens = clean_text.split()

#             chunk_tokens = []
#             seen = set()

#             for token in tokens:
#                 parts = token.split("_")
    
#                 for part in parts:
#                     if not part or part in stop_words:
#                         continue

#                     stem = stemmer.stem(part)

#                     if stem not in seen:
#                         chunk_tokens.append(stem)
#                         seen.add(stem)
            
#             all_tokens.append(chunk_tokens)
#         # print(all_tokens)
#         return all_tokens



"""Convert text into tokens for BM25."""

import string

from caseutil import to_lower
from nltk.stem import PorterStemmer
from stopwords import get_stopwords

_PUNCT_TO_SPACE = str.maketrans(
    {char: " " for char in string.punctuation if char != "_"}
)
_STEMMER = PorterStemmer()
_STOPWORDS = frozenset(get_stopwords("english"))

class Tokenizer:

    def convert_to_lower_question(self, list_questions) -> None:
        
        all_questions_lower = []
        for l in list_questions:
            list_q = l.values()
            for i in list_q:
                for k in i:
                    question = k['question'].lower()
                    all_questions_lower.append(question)
        return (all_questions_lower)

    # def tokenize(self,text: str) -> list[str]:
    #     """Convert text into normalized lowercase tokens."""
    #     tokens: list[str] = []
    #     for raw in text.translate(_PUNCT_TO_SPACE).split():
    #         low = raw.lower()
    #         if low not in _STOPWORDS:
    #             tokens.append(low)

    #         for part in to_lower(raw).split():
    #             part = part.lower()
    #             if part != low and part not in _STOPWORDS:
    #                 tokens.append(part)

    #         if len(low) > 4 and "_" not in low:
    #             stem = str(_STEMMER.stem(low))
    #             if stem != low and stem not in _STOPWORDS:
    #                 tokens.append(stem)
    #     return tokens

    def tokenize(self, text: str) -> list[str]:
        """Convert text into normalized lowercase tokens."""
        tokens: list[str] = []
        for raw in text.translate(_PUNCT_TO_SPACE).split():
            for part in raw.split("_"):
                part = part.strip().lower()
                if not part or part in _STOPWORDS:
                    continue
                tokens.append(part)
                if len(part) > 4:
                    stem = str(_STEMMER.stem(part))
                    if stem != part and stem not in _STOPWORDS:
                        tokens.append(stem)
        return tokens