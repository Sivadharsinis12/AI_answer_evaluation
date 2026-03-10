from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def evaluate_answer(model_answer, student_answer, max_marks):

    documents = [model_answer, student_answer]

    tfidf = TfidfVectorizer()

    vectors = tfidf.fit_transform(documents)

    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

    marks = round(similarity * max_marks)

    return similarity, marks