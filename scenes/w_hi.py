import os;os.makedirs("out",exist_ok=True);open("out/x.txt","w").write("hi");print("hello",os.environ["STILLS"],os.environ["SCRIPT"])
