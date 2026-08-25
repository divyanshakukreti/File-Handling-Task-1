import os 
import shutil 
try:
#To write a new file
    f = open("NewInput" , "w")
    f.write("This is a new file made using file operation.")
    f.close()
#To write or append in an already existing file
    file = open("Input.txt", "a")
    file.write("This is written in file through file operation .")
    file.close()
except Exception as e:
    print("Some error has occured.")
#A function to read a file
def read(filename):
    try:
        file = open(filename , "r")
        text = file.read()
        print(text)
        file.close()
    except FileNotFoundError:
        print("File not found.")
#A function to rename a file taking original as input and returning renamed as output.
def rename(original , renamed):
    try:
        os.rename(original , renamed)
    except FileNotFoundError:
        print("File not found")
#A function to delete a file
def delete(filename):
    try:
        os.remove(filename)
    except FileNotFoundError:
        print("File not found")
#A function to move a file to specific folder
def move(filename , folder ):
    try:
        shutil.move(filename , f"{folder}/{filename}")
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print("Some error occured")



