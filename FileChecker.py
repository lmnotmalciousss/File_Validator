import os
def IsValidFileType(filepath, validType):
    if (os.path.exists(filepath) == False):
        return False
    extension = os.path.splitext(filepath)[1]
    return extension == validType

userfile = input("Please enter the name of the filepath. ")
print(IsValidFileType(userfile, "file"))
