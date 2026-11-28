import cv2 as cv

img = cv.imread('D:\\Code\\rm_vision2\\output\\lightbars.png')
cv.namedWindow('0')
cv.waitKey(0)
cv.imshow('0', img)
cv.waitKey(0)