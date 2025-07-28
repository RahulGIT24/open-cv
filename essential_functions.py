import cv2 as cv

img=cv.imread('images/download.jpeg')
cv.imshow('Image',img)

# Converting to Gray Scale
# gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# cv.imshow("Gray", gray)

# Blur
blur=cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)
cv.imshow("Blur",blur)

# Edge Cascade
# Get rid of some of the edges by applying slight blur
canny=cv.Canny(blur, 125, 175)
cv.imshow('Canny Edges',canny)

# Dialating the image
dilated=cv.dilate(canny,(3,3),iterations=2)
cv.imshow('Dialated',dilated)

# Eroding
eroded=cv.erode(dilated,(3,3), iterations=1)
cv.imshow("Eroded",eroded)

# Resize
resized=cv.resize(img,(500,500), interpolation=cv.INTER_CUBIC)
cv.imshow("Resized",resized)

# Cropping
cropped=img[50:200,200:400]
cv.imshow("Cropped",cropped)

cv.waitKey(0)