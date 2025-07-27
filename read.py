import cv2 as cv

# Reading images
# img=cv.imread('images/download.jpeg')

# cv.imshow("Image",img)

# Reading videos
capture=cv.VideoCapture('videos/5538137-hd_1920_1080_25fps.mp4')

while True:
    isTrue, frame = capture.read()
    cv.imshow('Video',frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break
capture.release()
cv.destroyAllWindows()

cv.waitKey(0)