import os
import json
import tensorflow as tf

from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2

from data_pipeline import train_ds, val_ds, class_names



IMG_SIZE = 224
NUM_CLASSES = len(class_names)
EPOCHS = 10


os.makedirs("models", exist_ok=True)



base_model = MobileNetV2(
    input_shape=(IMG_SIZE, IMG_SIZE, 3),
    include_top=False,
    weights="imagenet"
)


base_model.trainable = False



model = models.Sequential([
    
    base_model,

    layers.GlobalAveragePooling2D(),

    layers.Dropout(0.3),

    layers.Dense(
        256,
        activation="relu"
    ),

    layers.Dense(
        NUM_CLASSES,
        activation="softmax"
    )
])



model.compile(
    optimizer=tf.keras.optimizers.Adam(
        learning_rate=0.0001
    ),

    loss="sparse_categorical_crossentropy",

    metrics=[
        "accuracy"
    ]
)



model.summary()


callbacks = [

    tf.keras.callbacks.EarlyStopping(
        monitor="val_loss",
        patience=3,
        restore_best_weights=True
    ),

    tf.keras.callbacks.ModelCheckpoint(
        filepath="models/animal_classifier.keras",
        monitor="val_accuracy",
        save_best_only=True,
        mode="max"
    )

]


history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=EPOCHS,
    callbacks=callbacks
)



with open(
    "models/class_names.json",
    "w"
) as f:
    json.dump(
        class_names,
        f
    )


loss, accuracy = model.evaluate(val_ds)


print("\nValidation Accuracy:", accuracy)



model.save(
    "models/animal_classifier.keras"
)


print("\nModel saved successfully!")

print("\nTraining Complete!")