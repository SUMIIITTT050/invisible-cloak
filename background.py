import cv2 #opencv for image processing 
#creating a videocapture object
cap = cv2.VideoCapture(0) #this is my webcam

#getting the background image 
while cap.isOpened():
    red, background = cap.read() #simply reading from the webcam
    if red:
        cv2.imshow("image", background)
        if cv2.waitKey(5) == ord('q'):
            #save the background image
            cv2.imwrite("image.jpg",background)
            break
cap.release()
cv2.destroyAllWindows()