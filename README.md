# chroma-variance

Calculates and displays pixel-wise color variance, highlighting vibrant image regions.

## Description

This project analyzes a static color image to identify and visualize regions of high "colorfulness" or "vibrancy". It achieves this by computing the standard deviation of the Red, Green, and Blue channel values for each pixel. Pixels with a high standard deviation (meaning their R, G, B values are spread far apart) are typically more saturated or "colorful", while pixels with low standard deviation (like grays, whites, or blacks where R, G, B values are close to each other) appear less colorful.

The output is a grayscale image where the intensity of each pixel corresponds to its computed RGB standard deviation, normalized to a 0-255 range. Brighter pixels in the output map indicate more colorful regions in the original image.

## How to Run

1.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the script**:
    ```bash
    python main.py
    ```

## Output

The script will generate two image files in the same directory:
- `input_image.png`: A synthetic color image used as input for the analysis.
- `colorfulness_map.png`: The resulting grayscale image, where brighter areas represent more colorful regions in the input image.