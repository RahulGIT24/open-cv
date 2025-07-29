import cv2 as cv
import numpy as np

img=cv.imread("images/sample.jpg")
# cv.imshow("Sample Image",img)

# Averaging
average=cv.blur(img,(3,3))
cv.imshow("Average Blur",average)

# Guassian Blur
guass=cv.GaussianBlur(img,(3,3), 0)
cv.imshow('Guassian Blur',guass)

# Median Blur
median=cv.medianBlur(img, 3)
cv.imshow("Median Blur",median)

# Bilateral Blur
bilateral=cv.bilateralFilter(img, 10, 35, 25)
cv.imshow("Bilateral",bilateral)

cv.waitKey(0)