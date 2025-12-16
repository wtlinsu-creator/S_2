from data_input import colleagues

def print_coll_names(coll_names, index=0):
    if index < len(coll_names):
        print(coll_names[index])
        print_coll_names(coll_names, index + 1)


coll_names = list(colleagues.keys())
print_coll_names(coll_names)