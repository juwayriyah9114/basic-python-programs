import shutil 
try:
    name=input('Enter zip file name: ') 
    directory=input('Enter file directory: ') 
    file=shutil.make_archive(name,'zip',directory)
    print("ZIP file created successfully:", file)
except FileNotFoundError:
    print("file not found")