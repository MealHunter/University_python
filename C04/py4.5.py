#求质数的两种方法比较
#方法一
def isPrime(n):
    mid=int(pow(n,0.5)+1)
    for i in range(2,mid):
        if n%i==0:return False
    return True

primes=[]
for i in range(2,100):
    if isPrime(i):primes+=[i]
#方法二
print(primes)
from functools import reduce
print(reduce(lambda l,y:not 0 in map(lambda x:y%x,l) and l+[y] or l,range(2,100),[]))