import numpy as np
import os
import cv2 as cv

people=[]

for i in os.listdir('./Faces/train'):
    people.append(i)

haar_cascade=cv.CascadeClassifier('data/haarcascade_frontalface_default.xml')

features=np.load('features.npy',allow_pickle=True)
labels=np.load('labels.npy',allow_pickle=True)

face_recognizer=cv.face.LBPHFaceRecognizer.create()
face_recognizer.read('face_trained.yml')

img=cv.imread('./Faces/val/madonna/1.jpg')

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('Person',gray)

# Detect the face
faces_rect=haar_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=4)

for (x,y,w,h) in faces_rect:
    faces_roi=gray[y:y+h,x:x+w]

    label,confidence=face_recognizer.predict(faces_roi)
    print(f'Label = {people[label]} with confidence of {confidence}')

    cv.putText(img,str(people[label]), (20,20), cv.FONT_HERSHEY_COMPLEX, 1.0, (0,255,0), 2)
    cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)

cv.imshow("Detected Face",img)
cv.waitKey(0)