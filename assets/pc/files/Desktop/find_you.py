import cv2, glob, os

ref = cv2.imread("you.png")
ref = cv2.resize(ref, (64, 64))

for f in glob.glob("faces/*.jpg"):
    img = cv2.imread(f)
    if img is None:
        print("cant open", f)
        continue
    img = cv2.resize(img, (64, 64))
    d = cv2.norm(ref, img) / (64 * 64)
    print(os.path.basename(f), round(d, 2))
