nums=list(map(int,input().split()))
k=int(input())
freq={}
for n in nums:
    freq[n]=freq.get(n,0)+1
print(sorted(freq,key=freq.get,reverse=True)[:k])
