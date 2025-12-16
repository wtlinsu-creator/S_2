from data_input import input_coll, colleagues
from calculations import *
from general import *

def main():
    colleagues = input_coll()
    print(colleagues)

    calculate_wage(colleagues)

    coll_names = list(colleagues.keys())
    print_coll_names(coll_names)

if __name__ == "__main__":
    main()
