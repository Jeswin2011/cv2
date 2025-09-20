import cv2
import matplotlib.pyplot as plt
import numpy as np

image=cv2.imread("hiffpy.jpg")
imgrgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(imgrgb)
plt.title("RGB IMAGE")
plt.show()

image=cv2.imread("hiffpy.jpg")
imggray=cv2.cvtColor(imgrgb,cv2.COLOR_RGB2GRAY)
plt.imshow(imggray,cmap="gray")
plt.title("Gray IMAGE")
plt.show()

cropped_img=image[100:200,100:150]
cropped_img=cv2.cvtColor(cropped_img,cv2.COLOR_BGR2RGB)
plt.imshow(cropped_img)
plt.title("cropped IMAGE")
plt.show()

print(image.shape)
h,w,c=image.shape

center=(w//2,h//2)
print(center)

rotated=cv2.getRotationMatrix2D(center=center,angle=45,scale=1)
rotated=cv2.warpAffine(src=image,M=rotated,dsize=((w,h)))
plt.imshow(rotated)
plt.title("rotated IMAGE")
plt.show()

brightness_matrix=np.ones(imgrgb.shape,dtype="uint8")*225
brighter=cv2.add(imgrgb,brightness_matrix)
plt.imshow(brighter)
plt.title("brighter IMAGE")
plt.show()