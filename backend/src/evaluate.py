import json
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from data_pipeline import val_ds

model = tf.keras.models.load_model(
    "models/animal_classifier.keras"
)

with open("models/class_names.json", "r") as f:
    class_names = json.load(f)

loss, accuracy = model.evaluate(val_ds)

print(f"\nValidation Loss     : {loss:.4f}")
print(f"Validation Accuracy   : {accuracy:.4f}")

y_true = []
y_pred = []

for images, labels in val_ds:
    predictions = model.predict(images, verbose=0)
    predicted_labels = np.argmax(predictions, axis=1)
    y_true.extend(labels.numpy())
    y_pred.extend(predicted_labels)

print("\nClassification Report\n")

print(
    classification_report(
        y_true,
        y_pred,
        target_names=class_names,
        zero_division=0
    )
)

cm = confusion_matrix(y_true, y_pred)
disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=class_names
)

disp.plot(
    cmap="Blues",
    xticks_rotation=90,
    values_format="d"
)

plt.title("Confusion Matrix")
plt.show()