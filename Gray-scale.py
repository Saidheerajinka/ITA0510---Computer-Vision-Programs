import cv2
import numpy as np
import matplotlib.pyplot as plt

# Create a dummy image in case 'sample.jpg' does not exist
try:
    image = cv2.imread("sample.jpg")
    if image is None:
        raise FileNotFoundError
except Exception:
    # Generate a dummy RGB image (300x300)
    image = np.zeros((300, 300, 3), dtype=np.uint8)
    cv2.circle(image, (150, 150), 80, (255, 0, 0), -1) # Blue circle

# Convert the BGR image to Grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Convert BGR to RGB for correct display in matplotlib
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Display both images side-by-side using matplotlib instead of cv2.imshow
fig, axes = plt.subplots(1, 2, figsize=(10, 5))

axes[0].imshow(image_rgb)
axes[0].set_title("Original Image (RGB)")
axes[0].axis("off")

axes[1].imshow(gray_image, cmap="gray")
axes[1].set_title("Grayscale Image")
axes[1].axis("off")

plt.tight_layout()
plt.show()
