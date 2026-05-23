import numpy as np
import pandas as pd

import pickle
import json

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    roc_auc_score
)

# Load trained model
clf = pickle.load(open('model.pkl', 'rb'))

# Load test dataset
test_data = pd.read_csv('./data/features/test_bow.csv')

# Separate input features and target labels
X_test = test_data.iloc[:, 0:-1].values
y_test = test_data.iloc[:, -1].values

# Predict labels
y_pred = clf.predict(X_test)

# Predict probabilities
y_pred_proba = clf.predict_proba(X_test)[:, 1]

# Calculate evaluation metrics

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

# Precision
precision = precision_score(
    y_test,
    y_pred,
    pos_label='happiness'
)

# Recall
recall = recall_score(
    y_test,
    y_pred,
    pos_label='happiness'
)

# ROC AUC Score
auc = roc_auc_score(
    y_test,
    y_pred_proba
)

# Store metrics inside dictionary
metrics_dict = {
    'accuracy': accuracy,
    'precision': precision,
    'recall': recall,
    'auc': auc
}

# Save metrics into JSON file
with open('metrics.json', 'w') as file:
    json.dump(metrics_dict, file, indent=4)

print("Metrics saved successfully!")