import cv2 as cv
import matplotlib.pyplot as plt

img=cv.imread("images/download.jpeg")
cv.imshow("Sample",img)

# BGR to GrayScale
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('Gray',gray)

# BGR to HSV
hsv=cv.cvtColor(img,cv.COLOR_BGR2HSV)
cv.imshow("HSV",hsv)

# BGR to L*a*b
lab=cv.cvtColor(img,cv.COLOR_BGR2LAB)
cv.imshow("L*a*b",lab)

# plt.imshow(img)
# plt.show()

# BGR to RGB
rgb=cv.cvtColor(img,cv.COLOR_BGR2RGB)
cv.imshow("RGB",rgb)

# HSV to BGR
hsv_bgr=cv.cvtColor(hsv,cv.COLOR_HSV2BGR)
cv.imshow("BGR",hsv_bgr)

# LAB to BGR
lab_bgr=cv.cvtColor(lab,cv.COLOR_LAB2BGR)
cv.imshow("LAB",lab_bgr)

# plt.imshow(rgb)
# plt.show()

cv.waitKey(0)