import os
import shutil



source_file = os.path.abspath(__file__) 
homedir = os.getenv("USERPROFILE")
i = 0
def remove():
        global i
        print("searching...")
        for root, dirs, files in os.walk(homedir):
            for f in files:
                    if f.startswith("Marberg") and f.endswith((".py",".exe",".txt")):
                        path=os.path.join(root,f)
                        i=i+1
                        os.remove(path)
remove()


    
for root, dirs, files in os.walk(homedir):
    for d in dirs:
        path=os.path.join(root,"MarbergV01.py")
        if os.path.exists(path):
            print(">>FAILED TO CLEAR")
            break
            

if not i == 0:
    print("{} VIRUS DETECTED".format(i))
    print("CLEARED")
elif i==0:
    print("{} VIRUS DETECTED".format(i))



input("ENTER TO EXIT!")
