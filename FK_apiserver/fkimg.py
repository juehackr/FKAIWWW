import os
import gc
from PIL import Image, ImageOps #所属依赖 pillow
import sys
if len(sys.argv) != 3:
    sys.exit(1)
file = sys.argv[1]
filemask = sys.argv[2]
def mask_image(file, filemask):
    if os.path.isfile(file):
        with Image.open(file) as original_pil:    
            original_pil = original_pil.convert('RGBA')
            with Image.open(filemask) as mask_pil:
                mask_pil = mask_pil.convert('RGBA')
                new_alpha = mask_pil.getchannel('A')
                new_alpha = new_alpha.resize(original_pil.size)
            original_pil.putalpha(new_alpha)
            os.remove(filemask)
            original_pil.save(filemask, compress_level=4)
        gc.collect()
        return filemask
    return None
filemask = mask_image(file, filemask)