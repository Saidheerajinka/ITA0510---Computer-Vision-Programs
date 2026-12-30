import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read the input image
image = cv2.imread("sample.jpg")

# Check whether image is loaded
if image is None:
    print("Image not found. Creating sample image.")

    # Create sample grayscale image
    gray_image = np.random.randint(50, 150, (300, 300), dtype=np.uint8)
else:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply histogram equalization
equalized_image = cv2.equalizeHist(gray_image)

# Display original and equalized images
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(gray_image, cmap='gray', vmin=0, vmax=255)
plt.title("Original Grayscale Image")
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(equalized_image, cmap='gray', vmin=0, vmax=255)
plt.title("Histogram Equalized Image")
plt.axis('off')

plt.tight_layout()
plt.show()

print("Histogram Equalization Completed Successfully")
