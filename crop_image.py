from PIL import Image

# Load gambar ibad2 untuk mendapatkan dimensinya
ibad2 = Image.open('Img/ibad2.webp')
target_width, target_height = ibad2.size
print(f"Target size (ibad2): {target_width}x{target_height}")

# Load gambar full body asli
ibad_fullbody = Image.open('Img/ibad1.webp')
original_width, original_height = ibad_fullbody.size
print(f"Original size (full body): {original_width}x{original_height}")

# Crop dari bagian atas dengan ukuran yang sama seperti ibad1
# Crop format: (left, top, right, bottom)
# Kita ambil dari posisi top, centered horizontally
# Offset ke bawah sedikit
offset_down = 300  # crop dari paling atas
left = (original_width - target_width) // 2
top = offset_down
right = left + target_width
bottom = top + target_height

cropped = ibad_fullbody.crop((left, top, right, bottom))
print(f"Cropped size: {cropped.size}")
print(f"Crop position: left={left}, top={top}, right={right}, bottom={bottom}")

# Save hasil crop menimpa ibad1.webp
cropped.save('Img/ibad1.webp', 'WEBP')
print("Cropped image saved to Img/ibad1.webp")
