# Data Classification Using AI — Project 2

A KNN-based classification dashboard built with Streamlit. Covers the full ML pipeline from data loading through evaluation, including the elbow method for K tuning and a live predictor.

## What's inside

**Iris dataset (official submission)**
150 samples, 3 species classes, 4 features (sepal/petal length and width). Typically 97–100% accuracy since the classes are cleanly separable.

**Laptop brand dataset (bonus)**
~1,129 real laptop listings from 5 brands. Predicts manufacturer from specs (RAM, price, storage, screen size, CPU speed, weight). Accuracy sits around 45–50% — different brands make near-identical machines, so specs don't cleanly separate brand the way petal measurements separate iris species.

## Pipeline (per the project brief)

- Loads the dataset and previews it
- Scales features with StandardScaler (toggle in sidebar to see what happens without it)
- Splits into train and test sets — 80/20 default, shuffled
- Trains a KNeighborsClassifier with configurable K
- Evaluates with accuracy, precision, recall, F1, and a confusion matrix
- Elbow curve to visualize the error rate across K values 1–30
- Live prediction — move the sliders and see a real-time result

## How to run

Install dependencies:
```
pip install -r requirements.txt
```

Run the app:
```
streamlit run app.py
```

Opens at `http://localhost:8501`

## Files

```
project2/
├── app.py            Streamlit UI
├── model.py          Data loading, preprocessing, training, evaluation
├── style.css         Dashboard styling
├── requirements.txt  Dependencies
└── README.md
```

## Notes

- `load_iris()` falls back to scikit-learn's bundled copy if the network is unavailable
- `model.py` works standalone without Streamlit — import and call functions directly
- Both datasets use the exact same pipeline (prepare_data → train_model → evaluate_model)
