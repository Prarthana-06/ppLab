import random
import time
def insertion(arr):
    n=len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>= 0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr 
arr=[4,67,0,8]
print(insertion(arr))       

n_vales=[50000,10000,15000,20000,25000.30000]
time_taken=[]
for n in n_vales:
    arr=[random.randint(1,100000)for _ in range(n)]   
    sart=time.time()
    insertion(arr)
    end=time.time()
    elapsed=end-sart
    time_taken.append(elapsed)
    print(f"n={n},Time taken={elapsed:.6f} seconds")