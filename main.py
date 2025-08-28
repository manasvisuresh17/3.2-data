def arraysum(n):
    sum=0
    for i in n:
        sum=sum+i
    return sum
a=[12,23,34,44]
arraysum(a)
def summ(n):
    if n<=0:
        return
    return n+summ(n-1)
#n complexity
