from PIL import Image
import numpy as np


class ASCIIArtConverter:
    """Converts images to ASCII art."""
    
    CHAR_SETS = {
        'standard': '@%#*+=-:. ',
        'extended': '$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,"^`\'. ',
        'blocks': '█▓▒░ ',
        'simple': '#*+-. ',
        'dense': '@#%*+=-:. ',
    }
    
    def __init__(self, char_set='standard'):
        """Initialize converter with character set."""
        self.char_set = self.CHAR_SETS.get(char_set, self.CHAR_SETS['standard'])
        self.char_length = len(self.char_set)
    
    def image_to_ascii(self, image_path, width=100, height=None, color=False):
        """
        Convert image to ASCII art.
        
        Args:
            image_path: Path to input image
            width: Output width in characters
            height: Output height in characters (None = auto based on aspect ratio)
            color: Whether to preserve colors using ANSI codes
        
        Returns:
            ASCII art string
        """
        img = Image.open(image_path)
        
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        aspect_ratio = img.height / img.width
        if height is None:
            height = int(width * aspect_ratio * 0.55) 
        
        img = img.resize((width, height), Image.Resampling.LANCZOS)
        
        img_array = np.array(img)
        
        gray_array = np.dot(img_array[...,:3], [0.2989, 0.5870, 0.1140])
        
        ascii_art = []
        for row_idx, row in enumerate(gray_array):
            ascii_row = []
            for col_idx, brightness in enumerate(row):
                char_index = int((brightness / 255.0) * (self.char_length - 1))
                char = self.char_set[char_index]
                
                if color:
                    r, g, b = img_array[row_idx, col_idx]
                    color_code = f"\033[38;2;{r};{g};{b}m"
                    char = f"{color_code}{char}\033[0m"
                
                ascii_row.append(char)
            ascii_art.append(''.join(ascii_row))
        
        return '\n'.join(ascii_art)
    
    def image_to_ascii_simple(self, image_path, width=100, height=None):
        """
        Simplified version without color for text output.
        More efficient for saving to files.
        """
        img = Image.open(image_path)
        
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        aspect_ratio = img.height / img.width
        if height is None:
            height = int(width * aspect_ratio * 0.55)
        
        img = img.resize((width, height), Image.Resampling.LANCZOS)
        img_array = np.array(img)
        
        gray_array = np.dot(img_array[...,:3], [0.2989, 0.5870, 0.1140])
        
        ascii_art = []
        for row in gray_array:
            ascii_row = ''.join([
                self.char_set[int((brightness / 255.0) * (self.char_length - 1))]
                for brightness in row
            ])
            ascii_art.append(ascii_row)
        
        return '\n'.join(ascii_art)
