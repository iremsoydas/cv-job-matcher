import pandas as pd

df = pd.read_csv("data/LinkedIn_RDB_three-selected-columns.csv")

# Sadece ihtiyacımız olan sütunları tutuyoruz.
df = df[["job_id","title","description","job_location","work_type",
         "remote_allowed","level"]].copy()

# Boş seviyeleri "Belirtilmemiş" olarak dolduruyoruz.
df["level"] = df["level"].fillna("Belirtilmemiş")

# Aynı açıklamaya sahip ilanlar vardı, bunları teke indiriyoruz.
print("Önce:", len(df))
df = df.drop_duplicates(subset="description")
df = df.reset_index(drop=True)
print("Sonra:", len(df))

# Başlık + Açıklama => Birleşik metin haline getiriyoruz.
df["metin"] = df["title"] + " " + df["description"]

df.to_csv("data/ilanlar_temiz.csv", index=False)
print(df.head())