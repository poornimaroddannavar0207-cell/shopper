import sys
def total(price):
    return sum(price)
if __name__=='__main__':
    price=[float(x) for x in sys.argv[1:]]
    print("Total:",total(price))