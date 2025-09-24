#learn_function
'''
DAY LA PHUONG TRINH BAC 1 AX+B=0
A: HE SO A
B: HE SO B
RETURN: NGHIEM THEO A VA B
'''
def giai_ptb1(a,b):
    if a==0 and b==0:
        return "VO SO NGHIEM"
    elif a==0 and b!=0:
        return "VO NGHIEM"
    else:
        return -b/a

kq1=giai_ptb1(1,2)
print("0x+0=0==>", kq1)
#hàm đệ quy
def fib(n):
    if n<=2:
        return 1
    return fib(n-1) + fib(n-2)
def pick_fib(n):
    fi=fib(n)
    list_fib=[]
    for i in range(n,n+1):
        f_item=fib(i)
        list_fib.append(f_item)
    return fi,list_fib
x,y=pick_fib(6)
print('f6=',x)
print('list 1 to 6',y)
#product
class Product:
    def __init__(self,id=None,name=None,quantity=None,price=None):
        self.id=id
        self.name=name
        self.quantity=quantity
        self.price=price
