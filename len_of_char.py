def len_string(word):
    if word=="":
        return 0
    else:
        return 1 + len_string(word[1:])

print("Length Of Word",len_string("Welcome"))