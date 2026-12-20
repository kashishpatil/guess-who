import os
from PIL import Image,ImageTk

# Resize images of die faces and save to new folder
size_new = (275, 150)

# The code below was used to resize the images and save them in the same 
# folder.
for f in os.listdir('.') :
    if f.startswith('comp_card') :
        d = Image.open(f)
        fn, fext = os.path.splitext(f)
        d.thumbnail(size_new)
        d.save('{}.gif'.format(fn, fext))


