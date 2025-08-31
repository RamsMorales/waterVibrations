import os
import shutil

def main():
    src = "/Users/ramsonmunoz/Desktop/BVanHooz_Research/papers"
    dest = "/Users/ramsonmunoz/Desktop/BVanHooz_Research/papers/Images"

    srcfiles = os.listdir(src)
    for file in srcfiles:
        if file.endswith('.png'):
            shutil.move(os.path.join(src,file), os.path.join(dest,file))
            
if __name__ == "__main__":
    main()