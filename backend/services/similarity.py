from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils.text_preprocess import clean_text


def calculate_similarity(model_answer, student_answer):

    model_answer = clean_text(model_answer)
    student_answer = clean_text(student_answer)

    documents = [model_answer, student_answer]

    tfidf = TfidfVectorizer()

    vectors = tfidf.fit_transform(documents)

    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

    return similarity