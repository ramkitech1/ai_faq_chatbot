import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.preprocess import preprocess_text


class FAQChatbot:

    def __init__(self, dataset_path):

        
        self.df = pd.read_csv(dataset_path)

        
        self.df["clean_question"] = self.df["question"].apply(preprocess_text)

       
        self.vectorizer = TfidfVectorizer()

        self.question_vectors = self.vectorizer.fit_transform(
            self.df["clean_question"]
        )


    def get_response(self, user_question):

        
        user_question = preprocess_text(user_question)

        user_vector = self.vectorizer.transform([user_question])

        
        similarity = cosine_similarity(user_vector, self.question_vectors)

        best_match = similarity.argmax()
        score = similarity[0][best_match]

        if score < 0.3:
            return "Sorry, I could not understand your question."

        return self.df.iloc[best_match]["answer"]