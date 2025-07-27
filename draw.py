import cv2 as cv
import numpy as np

# img=cv.imread('images/download (2).jpeg')
# cv.imshow('Image',img)

blank = np.zeros((500,500,3), dtype='uint8')
cv.imshow('blank',blank)

# 1. Paint the image a certain colour
blank[200:300, 300:400] = 0,255,0
cv.imshow('green',blank)

# 2. Draw a rectangle
# cv.rectangle(blank,(0,0),(250,250) ,(0,250,0), thickness=cv.FILLED)
# cv.rectangle(blank,(0,0),(250,250) ,(0,250,0), thickness=2)
cv.rectangle(blank,(0,0),(blank.shape[1]//2, blank.shape[0]//2) ,(0,250,0), thickness=-1)
cv.imshow('Rectangle',blank)

# 3. Draw a circle
cv.circle(blank, (blank.shape[1]//2,blank.shape[0]//2), 40, (0,0,255), thickness=3)
cv.imshow('Circle',blank)

# 4. Draw a line
cv.line(blank,(0,0),(blank.shape[1]//2,blank.shape[0]//2),(255,255,255), thickness=3)
cv.imshow('Line',blank)

# 5. Write text on an image
cv.putText(blank,"Hello World", (225,225), fontFace=cv.FONT_HERSHEY_COMPLEX,fontScale=1.0, color=(0,0,255), thickness=2)
cv.imshow('Text',blank)

cv.waitKey(0)