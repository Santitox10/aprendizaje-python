import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from collections import Counter

mail = input('Ingresar el correo sospechoso: ')
spliteado = mail.split()


df = pd.read_excel('C:/Users/santi/Desktop/spam_words.xlsx')
df['Words'] = df['Words'].astype(str).str.lower()

spam_words = list(df['Words'].values)
spliteado = [w.lower() for w in spliteado]

cont_spliteado = Counter(spliteado)
cont_spam_words = Counter(spam_words)
coincidencias = cont_spliteado & cont_spam_words

total_coincidencias = sum(coincidencias.values())
print(total_coincidencias)
print(coincidencias)

df