#斐波那契数列
def fib(n):
    a,b=0,1
    while b<n:
        print(b)
        a,b=b,a+b
print(fib)

f=fib
print(f(100))