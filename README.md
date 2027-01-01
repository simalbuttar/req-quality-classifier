# Requirements Quality Classifier
Flags vague requirements (label 1) versus testable ones (label 0).

    pip install -r requirements.txt
    python train.py
    python -m pytest
    uvicorn app:app --reload   # then open http://127.0.0.1:8000/docs

data.csv has 202 labeled examples (AI-assisted and hand-written). Label 0 means a requirement has a clear pass or fail check; label 1 means it is too vague to test. Cross-validated accuracy: 81%. 
