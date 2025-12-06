import tensorflow as tf
import numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout

# Generate synthetic data (replace with actual image loading)
def generate_synthetic_data(num_samples=100, image_size=64):
    images = []
    labels = []
    for i in range(num_samples):
        # Simulate healthy leaf (label 0)
        if i % 2 == 0:
            image = np.random.randint(0, 256, size=(image_size, image_size, 3), dtype=np.uint8)
            images.append(image)
            labels.append(0)
        # Simulate diseased leaf (label 1)
        else:
            image = np.random.randint(0, 200, size=(image_size, image_size, 3), dtype=np.uint8)
            # Add some "disease" patterns
            for _ in range(5):
                x = np.random.randint(0, image_size)
                y = np.random.randint(0, image_size)
                size = np.random.randint(5, 15)
                color = np.random.randint(0, 100)
                image[x:x+size, y:y+size] = color
            images.append(image)
            labels.append(1)
    return np.array(images), np.array(labels)

# Load and preprocess data
images, labels = generate_synthetic_data()
images = images.astype('float32') / 255.0  # Normalize pixel values

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(images, labels, test_size=0.2, random_state=42)

# Define the model
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=X_train.shape[1:]),
    MaxPooling2D((2, 2)),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dense(64, activation='relu'),
    Dropout(0.5),
    Dense(1, activation='sigmoid')  # Binary classification (healthy/diseased)
])

# Compile the model
model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

# Train the model
model.fit(X_train, y_train, epochs=10, batch_size=32, validation_data=(X_test, y_test))

# Evaluate the model
loss, accuracy = model.evaluate(X_test, y_test)
print(f"Loss: {loss}")
print(f"Accuracy: {accuracy}")

# Example prediction (using the first test image)
prediction = model.predict(np.expand_dims(X_test[0], axis=0))
print(f"Prediction for first test image: {prediction[0][0]}")
if prediction[0][0] > 0.5:
    print("Diagnosis: Diseased leaf")
    print("Recommendation: Apply fungicide and monitor plant health.")
else:
    print("Diagnosis: Healthy leaf")
    print("Recommendation: Continue regular care.")