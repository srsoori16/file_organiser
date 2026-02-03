 import os
def arrange_files(files,ext):
    files_with_extension = [file for file in files if file.endswith(ext)]
    print(files_with_extension)
    i = 1
    if not(os.path.exists("aot_images")):
        os.mkdir("aot_images")
    for file in files_with_extension:
        os.rename(file,f"aot_images/aot-{i}{ext}")
        i+=1

files = os.listdir()
arrange_files(files,".jpg")