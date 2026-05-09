def partition(ls, start, end):
    pivot = ls[start]
    left = start+1
    right = end
    
    while True:
        while ls[left]<=pivot and left<end:
            left += 1
        
        while ls[right]>pivot and right>=start:
            right -= 1

        if left<right:
            ls[left], ls[right] = ls[right], ls[left]
        else:
            break
    
    ls[start], ls[right] = ls[right], pivot
    
    return right

def quicksort(ls, first, last):
    if last-first>0:
        partition_point = partition(ls, first, last)
        quicksort(ls, first, partition_point-1)
        quicksort(ls, partition_point+1, last)

def quick_sort(ls, inplace=False):
    if not inplace:
        ls = ls.copy()
    quicksort(ls, 0, len(ls)-1)
    if not inplace:
        return ls


if __name__=='__main__':
    import time
    import numpy as np
    ls = np.random.randint(0, 1000, size=10)
    x = time.perf_counter()
    quick_sort(ls, inplace=True)
    y = time.perf_counter()
    print(ls, y-x)
