import pandas as pd

df = pd.read_csv('media_data.csv')
print(f"Исходный размер: {df.shape}")

print("ДУБЛИКАТЫ")

print("\nПолные дубликаты", df.duplicated().sum())

print("\nДубликаты по id и title:", df.duplicated(subset=['id', 'title']).sum())

print("\nУникальные:")
title_counts = df['title'].value_counts()
print(title_counts)

df_clean = df.drop_duplicates(subset=['id', 'title'], keep='first')
print(df_clean.shape)

print("\nУникальные названия после очистки:")
print(df_clean['title'].value_counts())

print()
print(df_clean.head(15))

print(f"\nБыло строк: {df.shape[0]}")
print(f"Стало строк: {df_clean.shape[0]}")
print(f"Удалено: {df.shape[0] - df_clean.shape[0]}")

df_clean.to_csv('media_data_cleaned.csv', index=False)

print('\nСтатистика')

print(f"\nВсего записей: {len(df_clean)}")
print(f"Уникальных названий: {df_clean['title'].nunique()}")
print(f"Типы медиа: {df_clean['type'].unique().tolist()}")

print(f"\nПо типам")
media_by_type = df_clean['type'].value_counts()
for media_type, count in media_by_type.items():
    print(f"{media_type}: {count}")

print(f"\nРейтинги")
rated = df_clean[df_clean['rating'] > 0]
if len(rated) > 0:
    print(f"\nСредний рейтинг: {rated['rating'].mean():.1f}")
    print(f"Лучший рейтинг: {rated['rating'].max()}")
    print(f"Оценено: {len(rated)} из {len(df_clean)}")
else:
    print("Нет оценённых записей")

df_clean.to_csv('media_data_final.csv', index=False, encoding='utf-8')
