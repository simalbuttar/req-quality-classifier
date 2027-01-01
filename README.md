# Requirements Quality Classifier
Flags vague requirements (label 1) versus testable ones (label 0).

    pip install -r requirements.txt
    python train.py
    python -m pytest
    uvicorn app:app --reload   # then open http://127.0.0.1:8000/docs

data.csv is a 202-example AI-assisted / self set. Review it and expand it to 200+ before quoting any results.
