import tensorflow as tf
from tensorflow.keras import layers

DATASET_PATH = 'dataset/animals'

IMG_SIZE = 224
BATCH_SIZE = 32
SEED = 42

train_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset='training',
    seed=SEED,
    image_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset='validation',
    seed=SEED,
    image_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE
)

class_names = train_ds.class_names

print("\nAnimal Classes:")
print(class_names)
print("\nTotal Classes:", len(class_names))

normalization_layer = layers.Rescaling(1./255)

train_ds = train_ds.map(
    lambda x, y: (normalization_layer(x), y)
)

val_ds = val_ds.map(
    lambda x, y: (normalization_layer(x), y)
)

data_augmentation = tf.keras.Sequential([

    layers.RandomFlip(
        "horizontal"
    ),

    layers.RandomRotation(
        0.1
    )
])

train_ds = train_ds.map(
    lambda x, y: (data_augmentation(x), y)
)

AUTOTUNE = tf.data.AUTOTUNE

train_ds = train_ds.cache().prefetch(
    buffer_size=AUTOTUNE
)
val_ds = val_ds.cache().prefetch(
    buffer_size=AUTOTUNE
)

print("\nChecking Dataset Pipeline...")

for images, labels in train_ds.take(1):

    print(
        "Image batch shape:",
        images.shape
    )
    print(
        "Label batch shape:",
        labels.shape
    )

print("\nImage Pipeline Ready!")
  