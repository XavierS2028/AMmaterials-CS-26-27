# CRUD.py

'''
Create
Read
Update
Delete

Mode options are:
    "r"ead (do more with +)
    "w"rite (+ create a new file or overwrite a file)
    "a"ppend (adds items to the end of a file)
    "x"ecute (execute or create a new file)

Write will overwrite existing file contents and create new contents
X mode will create and write a file ONLY if it doesn't already exist

with open(<filename>, <mode>) as <alias>:
    # Do something
    alias.close()
'''

with open("pokedex.txt", "w") as file:
    file.write("1, Pikachu 500")