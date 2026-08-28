import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
nltk.download("wordnet")

stop_words=set(stopwords.words('english'))
lemmatizer=WordNetLemmatizer()

def preprocess_text(text):

    text=text.lower()

    text=re.sub(r"[^a-zA-Z0-9\s#+.]"," ",text)

    text=re.sub(r"\s+"," ",text).strip()

    tokens=word_tokenize(text)

    tokens=[word for word in tokens if word not in stop_words]

    tokens=[lemmatizer.lemmatize(word) for word in tokens]

    return " ".join(tokens)