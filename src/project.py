#import image with pillow
#import numpy 
#import bisect
from PIL import Image
from bisect import bisect_left
import numpy as np

#define/assign grayscale values 
charaset = (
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
def resize_img(image, new_width):
    width, height = image.size
    new_height = int((new_width * height/width)/2.5)
    return image.resize((round(new_width), round(new_height)))

#convert image to greyscale
def greyscale():

#convert image to ascii
def ascii_conversion():
``
#convert new ascii image to a string
def convert_str():

#execute main
def main():



if __name__ == '__main__':
    main()


