import pandas as pd
df = pd.read_csv('netflix_large_raw.csv')
import matplotlib.pyplot as plt
print(df.info())
# Boş dəyərləri yoxla
print("\nBoş dəyərlərin sayı:")
print(df.isnull().sum())

# İlk 5 sətri göstər
print("\nİlk 5 sətr:")
print(df.head())
#data temizleme
df["director"].fillna("Unknown" ,inplace=True)
df["country"].fillna("Unknown" ,inplace=True)
df["date_added"].fillna("Unknown" ,inplace=True)
df["rating"].fillna("Unknown" ,inplace=True)
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
df.drop_duplicates(inplace=True)
def get_duration_type(x):
    if "min" in x:
        return "Movie"
    elif "Season" in x:
        return "TV Show"
    else:
        return "Unknown"
df["duration_type"] = df["duration"].apply(get_duration_type)
print("Boş dəyərlər (yenidən yoxlama):")
print(df.isnull().sum())

print("\nCədvəlin ölçüsü:", df.shape)
film_sayi = df["duration_type"].value_counts()
umumi = film_sayi.sum()
print(f"Umumi film sayi kateqoriyalara gore:")
print(film_sayi)
print(f"Umumi film sayi:")
print(umumi)
print("En aktiv 5 rejissor:")
print(df["director"].value_counts().head(5))
print("En mehsuldar il:")
print(df["release_year"].value_counts().head(10))


#NETFLIX FILM DATASININ ANALIZI VE VIZULIZASIYASI

# 1. Film və TV Show sayı
df["duration_type"].value_counts().plot(kind="bar", color="skyblue")
plt.title("Film və TV Show sayı")
plt.xlabel("Tip")
plt.ylabel("Say")
plt.show()

# 2. Ən çox film istehsal edən 5 ölkə
df["country"].value_counts().head(5).plot(kind="bar", color="orange")
plt.title("Ən çox film istehsal edən ölkələr")
plt.xlabel("Ölkə")
plt.ylabel("Say")
plt.show()


