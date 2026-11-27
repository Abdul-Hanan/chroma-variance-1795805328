import cv2
import numpy as np

def generate_test_image(width=400, height=400):
    """
    Generates a synthetic test image with various color regions to demonstrate
    standard deviation of RGB channels.
    OpenCV uses BGR channel order by default.
    """
    img = np.zeros((height, width, 3), dtype=np.uint8)

    # Top-left: Pure Red (high std dev)
    img[0:height//2, 0:width//2] = [0, 0, 255]

    # Top-right: Pure Green (high std dev)
    img[0:height//2, width//2:width] = [0, 255, 0]

    # Bottom-left: Pure Blue (high std dev)
    img[height//2:height, 0:width//2] = [255, 0, 0]

    # Bottom-right: Pure Yellow (Red + Green, high std dev)
    img[height//2:height, width//2:width] = [0, 255, 255]

    # Central square: Medium Gray (zero std dev)
    center_size = min(width, height) // 4
    start_x = (width - center_size) // 2
    start_y = (height - center_size) // 2
    img[start_y:start_y+center_size, start_x:start_x+center_size] = [128, 128, 128]

    # Small top-left square: Light Gray (low std dev, not zero)
    img[20:60, 20:60] = [150, 160, 170] # B=170, G=160, R=150

    # Horizontal stripe: White (zero std dev)
    img[height//4 - 10 : height//4 + 10, :] = [255, 255, 255]

    # Horizontal stripe: Black (zero std dev)
    img[height*3//4 - 10 : height*3//4 + 10, :] = [0, 0, 0]

    return img

def main():
    print("Starting chroma-variance analysis...")

    # 1. Generate the input image
    input_image = generate_test_image()
    input_filename = "input_image.png"
    cv2.imwrite(input_filename, input_image)
    print(f"Generated and saved input image to {input_filename}")

    # Ensure the image is a 3-channel color image
    if len(input_image.shape) < 3 or input_image.shape[2] != 3:
        print("Error: Input image must be a 3-channel color image.")
        return

    # Convert image to float32 for accurate standard deviation calculation
    # OpenCV loads images as BGR. np.std will operate across the B, G, R values for each pixel.
    img_float = input_image.astype(np.float32)

    # Compute the standard deviation of B, G, R channels for each pixel
    # axis=2 ensures the std dev is calculated across the channel dimension
    pixel_std_dev_map = np.std(img_float, axis=2)

    # Normalize the standard deviation map to the 0-255 range (uint8)
    # The maximum possible std dev for 0-255 RGB values is approximately 120.2
    # cv2.normalize scales the current min/max values in pixel_std_dev_map
    # to the target range [0, 255].
    output_image_normalized = np.zeros_like(pixel_std_dev_map, dtype=np.uint8)
    cv2.normalize(pixel_std_dev_map, output_image_normalized, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)

    # Save the resulting grayscale image.
    # Brighter pixels in this map indicate higher RGB standard deviation,
    # visually highlighting more colorful/vibrant regions.
    output_filename = "colorfulness_map.png"
    cv2.imwrite(output_filename, output_image_normalized)
    print(f"Computed and saved colorfulness map to {output_filename}")
    print("Analysis complete.")

if __name__ == "__main__":
    main()