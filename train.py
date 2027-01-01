import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline

df = pd.read_csv("data.csv")  # label: 1 = vague, 0 = testable
model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression())
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
preds = cross_val_predict(model, df.text, df.label, cv=cv)
print(classification_report(df.label, preds, target_names=["testable", "vague"]))
joblib.dump(model.fit(df.text, df.label), "model.joblib")
