# KAVRAMLAR

Baseline: En basit çalışma alanım. deneme.py gibi. İleriki kodlarımla karşılaştırabilirim.
TF-IDF: TF(Kelime sıklığı), metinde bir kelimeden kaç tane geçtiğini sayı ile ifade eder. IDF(Ters belge sıklığı), kelime metinde ne kadar nadir? "ve", "bir" değersizdir. Sayı ile ifade edilir.
Kosinüs benzerliği: 0 ile 1 arasında değer alır. 1e yaklaştıkça karşılaştırılan iki metin arasındaki benzerliğin arttığını anlarız.
Embedding (Anlamsal gömme): TF-IDF'nin yapamadığını yapar. Anlama göre eşleştirme. Sayısal değer verir yine. Örnek: "Python bilen geliştirici" ile "Python programmer" yakın çıkar.
Sentence-transformers: Python kütüphanesi modeli, baştan eğitmiyoruz. Diğer dilleri de destekliyor.

# VERİ SETİ OKUMA (ÖZELLİK VE FONKSİYON AÇIKLAMA)

df.shape: DataFrame'in satır ve sütun sayısını verir.
df.head(): DataFrame'in ilk 5 satırını gösterir.
df.isnull().sum(): DataFrame'in her sütunda kaç boş değer olduğunu sayar.