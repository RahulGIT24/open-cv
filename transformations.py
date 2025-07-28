import cv2 as cv
import numpy as np

img=cv.imread("images/download (1).jpeg")

cv.imshow("Sample",img)

# Translation
def translate(img, x, y):
    transMat = np.float64([[1,0,x],[0,1,y]])
    dimensions=(img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimensions)

# -x ---> Left
# -y ---> Up
# x ---> Right
# y ---> Down

translated=translate(img,-100,100)

cv.imshow("Translated",translated)

# Rotation
def rotate(img,angle,rotationPoint=None):
    (height,width)=img.shape[:2]

    if rotationPoint==None:
        rotationPoint=(width//2,height//2)
    
    rotMat=cv.getRotationMatrix2D(rotationPoint,angle,1.0)

    dimensions=(width,height)

    return cv.warpAffine(img,rotMat,dimensions)

rotated=rotate(img,-45)
cv.imshow("Rotated",rotated)

# Resizing
resized=cv.resize(img, (500,500), interpolation=cv.INTER_CUBIC)
cv.imshow("Resized",resized)

# Flipping an image
# 0 -> Flip vertically
# 1 -> Flip horizontally
# -1 -> both 
flip=cv.flip(img,0)
cv.imshow("Flipped",flip)

# Cropping
cropped=img[50:200,200:400]
cv.imshow("Cropped",cropped)

cv.waitKey(0)