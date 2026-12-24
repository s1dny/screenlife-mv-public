import os

for i, f in enumerate(sorted(os.listdir("."))):
    if f.lower().endswith(".jpg"):
        os.rename(f, f"DSC{i:05}.jpg")
