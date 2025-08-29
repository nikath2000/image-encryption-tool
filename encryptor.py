from PIL import Image

def encrypt_image(image_path, output_path, key):
    img = Image.open(image_path)
    
    if img.mode not in ['RGB', 'L']:
        img = img.convert('RGB')  # Convert to RGB if unsupported format

    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            if img.mode == 'RGB':
                r, g, b = pixels[i, j]
                pixels[i, j] = (
                    (r + key) % 256,
                    (g + key) % 256,
                    (b + key) % 256
                )
            elif img.mode == 'L':  # Grayscale image
                gray = pixels[i, j]
                pixels[i, j] = (gray + key) % 256

    img.save(output_path)
    print(f"✅ Encrypted image saved to {output_path}")


def decrypt_image(image_path, output_path, key):
    img = Image.open(image_path)

    if img.mode not in ['RGB', 'L']:
        img = img.convert('RGB')

    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            if img.mode == 'RGB':
                r, g, b = pixels[i, j]
                pixels[i, j] = (
                    (r - key) % 256,
                    (g - key) % 256,
                    (b - key) % 256
                )
            elif img.mode == 'L':
                gray = pixels[i, j]
                pixels[i, j] = (gray - key) % 256

    img.save(output_path)
    print(f"✅ Decrypted image saved to {output_path}")

# 🔽 Replace path below with any image you have
encrypt_image("images.jpeg", "encrypted.jpg", key=50)
decrypt_image("encrypted.jpg", "decrypted.jpg", key=50)
