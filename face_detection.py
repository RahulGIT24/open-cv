import cv2 as cv

img=cv.imread('images/person.jpg')

img=cv.resize(img, (500,500), interpolation=cv.INTER_CUBIC)
cv.imshow("Resized",img)

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('Gray',gray)

haar_cascade=cv.CascadeClassifier('data/haarcascade_frontalface_default.xml')

faces_rect=haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)

print(f'Number of faces found = {len(faces_rect)}')

for (x,y,w,h) in faces_rect:
    detected=cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),thickness=2)
cv.imshow('Detedted',img)

cv.waitKey(0)