import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

# Modele Random Forest du TP 3
m = joblib.load('models/model.pkl')

# Donnees des transactions
df = pd.read_csv('data/transactions.csv')

X = df.drop(columns='fraude')
y = df['fraude']

# Decoupage train/test
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Dossier de Mme Benali
CAS = pd.DataFrame([{
    'montant': 1800.0,
    'anciennete': 30,
    'freq_24h': 4,
    'nuit': 1
}])
