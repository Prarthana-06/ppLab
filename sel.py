import random
import time
    
def selection_sort(arr):
    n=len(arr)
    for i in range(n-1):
        min_index=i
        for j in range(i+1,n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i],arr[min_index]=arr[min_index],arr[i]
    return arr
arr=[67,89,4,9,0]
print(selection_sort(arr))     

n_values = [5000, 10000, 15000, 20000, 25000, 30000]
time_taken = []


for n in n_values:
    arr = [random.randint(1, 100000) for _ in range(n)]


    start_time = time.time()
    selection_sort(arr)
    end_time = time.time()


    elapsed_time = end_time - start_time
    time_taken.append(elapsed_time)


    print(f"n = {n}, Time Taken = {elapsed_time:.6f} seconds")
 
