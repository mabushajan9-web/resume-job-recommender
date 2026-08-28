from sklearn.feature_extraction.text import TfidfVectorizer

class TFIDFMatcher:

    def __init__(self):
        self.vectorizer=TfidfVectorizer(ngram_range=(1,2))

    def fit(self,documents):
        return self.vectorizer.fit_transform(documents)

    def transform(self,documents):
        return self.vectorizer.transform(documents)