
import string
from nltk.stem import PorterStemmer
from stopwords import get_stopwords


_PUNCT_TO_SPACE = str.maketrans(
    {char: " " for char in string.punctuation if char != "_"}
)
_STEMMER = PorterStemmer()
_STOPWORDS = frozenset(get_stopwords("english"))


class Tokenizer:
    """ this class for tokenizection part """

    def questions_list(self, list_questions: list) -> list:
        """ this method for  create a list of questions"""
        all_questions = []
        for k in list_questions:
            list_q = k.values()
            for i in list_q:
                for k in i:
                    all_questions.append({
                        "question_id": k['question_id'],
                        "question": k['question']
                    })
        return all_questions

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
