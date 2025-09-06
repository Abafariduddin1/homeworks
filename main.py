import cv2
import os
images = os.listdir("L.7/Images")
listimage = []
for i in images:
    listimage.append("L.7/Images/" + i)
videow = cv2.VideoWriter("vids.mkv",cv2.VideoWriter_fourcc(*"DIVX"),30,(1280,720))
for i in range(len(listimage)-1, -1, -1):
    imgread = cv2.imread(listimage[i])
    videow.write(imgread)
videow.release()    