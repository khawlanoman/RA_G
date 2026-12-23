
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
    
    def questions_list(self,list_questions) -> list[str]:
        all_questions = []
        for l in list_questions:
            list_q = l.values()
            for i in list_q:
                for k in i:
                    
                    all_questions.append({
                        "question_id" : k['question_id'],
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