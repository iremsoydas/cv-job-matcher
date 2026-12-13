from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

cv = "Python ve SQL biliyorum, makine öğrenmesi kursu aldım"

ilanlar = [
    "Python ve makine öğrenmesi bilen yazılımcı aranıyor",
    "Muhasebe deneyimi olan eleman aranıyor",
    "SQL ve veritabanı bilen geliştirici aranıyor",
    "Python ve makine öğrenmesi bilen yazılımcı aranıyor",
    "Python programmer needed with machine learning experience",
]

vectorizer = TfidfVectorizer()
matris = vectorizer.fit_transform([cv]+ilanlar)

skorlar = cosine_similarity(matris[0], matris[1:])

#print(skorlar) matris biçiminde çıktı veriyor, çift parantezli. düz liste istersek print(skorlar[0]) şeklinde yazabiliriz.
print(skorlar)
#print(skorlar[0])