#!/usr/bin/env python3
"""
Create placeholder drink images using PIL

This module generates placeholder images for drinks in the Party Drink Tracking App.
It creates simple colored rectangles with drink names for use when actual drink
images are not available.

Features:
- Creates placeholder images for all drink types
- Uses PIL (Pillow) for image generation
- Saves images in the drinks directory
- Supports customizable colors and sizes

Usage:
    python create_placeholder_images.py

Copyright (C) 2025 Brighter Sight

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_placeholder_image(name, size=(200, 200), color=(100, 150, 200)):
    """
    Create a placeholder image for a drink with the drink name.
    
    Args:
        name (str): Name of the drink to display on the image.
        size (tuple): Image dimensions as (width, height). Defaults to (200, 200).
        color (tuple): RGB color values for the background. Defaults to (100, 150, 200).
    
    Returns:
        PIL.Image: A PIL Image object with the drink name centered on a colored background.
    """
    img = Image.new('RGB', size, color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a default font, fallback to basic if not available
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    # Draw drink name
    text = name.replace(' ', '\n')
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (size[0] - text_width) // 2
    y = (size[1] - text_height) // 2
    
    draw.text((x, y), text, fill='white', font=font, align='center')
    
    return img

def main():
    """
    Create placeholder images for all drinks in the drink database.
    
    Generates placeholder images for all drink types defined in the drinks
    dictionary. Each drink gets a unique color and the drink name is
    displayed on the image. Images are saved to the drinks directory.
    
    The function creates the drinks directory if it doesn't exist and
    generates images for: Beer, Wine, Vodka Shot, Whiskey Shot, Rum Shot,
    Tequila Shot, Gin Shot, Champagne, Cocktail, and Cider.
    """
    # Ensure drinks directory exists
    os.makedirs('drinks', exist_ok=True)
    
    # Drink names and colors
    drinks = [
        ('beer.jpg', 'Beer', (255, 193, 7)),
        ('wine.jpg', 'Wine', (220, 53, 69)),
        ('vodka.jpg', 'Vodka', (108, 117, 125)),
        ('whiskey.jpg', 'Whiskey', (139, 69, 19)),
        ('rum.jpg', 'Rum', (40, 167, 69)),
        ('tequila.jpg', 'Tequila', (255, 193, 7)),
        ('gin.jpg', 'Gin', (23, 162, 184)),
        ('champagne.jpg', 'Champagne', (255, 255, 255)),
        ('cocktail.jpg', 'Cocktail', (255, 105, 180)),
        ('cider.jpg', 'Cider', (255, 140, 0)),
    ]
    
    print("Creating placeholder drink images...")
    
    for filename, name, color in drinks:
        img = create_placeholder_image(name, color=color)
        img.save(f'drinks/{filename}')
        print(f"Created: drinks/{filename}")
    
    print("All placeholder images created!")

if __name__ == "__main__":
    main()
