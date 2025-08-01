import os
import cv2 as cv
import numpy as np
people = []

haar_cascade=cv.CascadeClassifier('data/haarcascade_frontalface_default.xml')

for i in os.listdir('./Faces/train'):
    people.append(i)

features=[]
labels=[]

def create_train():
    for person in people:
        path = os.path.join('./Faces/train',person)
        label=people.index(person)

        for img in os.listdir(path):
            img_path=os.path.join(path,img)
            img_arr=cv.imread(img_path)
            gray=cv.cvtColor(img_arr,cv.COLOR_BGR2GRAY)

            faces_rect=haar_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=4)

            for (x,y,w,h) in faces_rect:
                faces_roi=gray[y:y+h,x:x+w]
                features.append(faces_roi)
                labels.append(label)
create_train()
print('Training Done ----------------------------------------------')

# Convert to numpy arrays
features=np.array(features, dtype='object')
labels=np.array(labels)

face_recognizer=cv.face.LBPHFaceRecognizer.create()

# Train the recognizer
face_recognizer.train(features,labels)

face_recognizer.save('face_trained.yml')

np.save('features.npy',features)
np.save('labels.npy',labels)