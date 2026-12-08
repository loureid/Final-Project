#import image with pillow
#import numpy 
#import bisect
from PIL import Image
from bisect import bisect_left
import numpy as np

#define/assign grayscale values 
CHAR = (
    "$@B%8&WM#*oahkbdpqwm"
    "ZO0QLCJUYXzcvunxrjft"
    "/|()1}{[]?-_+~<>i!lI;:,"
    "^`'. "
)
#comb through values using bisect_left in new function
    #bisect will maintain each values appropriate spot in the image
def comb_closest(img_list: list[int], img_number: int):
    point = bisect_left(img_list, img_number)
    if point == 0:
        return img_list[0]
    if point == len(img_list):
        return img_list[-1]
    before = img_list[point - 1]
    after = img_list[point]
    if after - img_number < img_number - before:
        return after
    else:
        return before


#resize image
def resize_img(image: Image, new_width: int=300):
    width, height = image.size
    new_height = int((new_width * height/width)/2.5)
    return image.resize((round(new_width), round(new_height)))

#convert image to greyscale
def greyscale(image: Image):
    return image.convert("L")


#convert image to ascii
def ascii_conversion(image: Image, light_mode: bool = True):
    pix = np.array(image.getdata())
    direction = 1 if light_mode else -1 
    #this will help ensure the ascii prints correctly depending on light vs dark mode
    char = CHAR[::direction]
    min_pix = pix.min()
    max_pix = pix.max()
    lst = np.arange(min_pix, max_pix+1)
    lchunks = np.array_split(lst, len(char))

    values = [chunk[0] for chunk in lchunks]
    avg_vals = dict(zip(values, char))
    ascii_str = ''.join(
        avg_vals[comb_closest(values, pixel)]
        for pixel in pix
    )
    return ascii_str


#convert new ascii image to a string
def convert_str(path: str):
    image = Image.open(path)
    image = resize_img(image)
    greyscale_image = greyscale(image)
    ascii_str = ascii_conversion(greyscale_image)
    img_width = greyscale_image.width
    ascii_str_len = len(ascii_str)
    ascii_img = ""
    for i in range(0, ascii_str_len, img_width):
        ascii_img += ascii_str[i:i+img_width] + "\n"
    return ascii_img


#execute main
def main():
    ascii_img = convert_str(r"C:/Users/lou/Pictures/hands.jpg")
    name = input("image name: ")
    with open("{}.txt".format(name), "w") as f:
        f.write(ascii_img)
    print(ascii_img)


if __name__ == '__main__':
    main()


