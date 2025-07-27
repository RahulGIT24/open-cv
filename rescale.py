import cv2 as cv

# Rescaling
def rescaleFrame(frame,scale=0.5):
    # Works for images, videos and live videos
    width=int(frame.shape[1] * scale)
    height=int(frame.shape[0] * scale)

    dimensions = (width,height)

    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)

# Reading images
img=cv.imread('images/download.jpeg')
resized_image=rescaleFrame(img)
# cv.imshow("Image",img)
cv.imshow("Image",resized_image)

# Reading videos
capture=cv.VideoCapture('videos/5538137-hd_1920_1080_25fps.mp4')

while True:
    isTrue, frame = capture.read()
    resized_frame=rescaleFrame(frame)
    # cv.imshow('Video',frame)
    cv.imshow('Video',resized_frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv.destroyAllWindows()

# Changing resolution
def changeRes(width,height):
    capture.set(3,width)
    capture.set(4,height)

cv.waitKey(0)