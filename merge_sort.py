def merge_sort(ls):
    if len(ls) > 1:
        mid = len(ls)//2
        left = ls[:mid]
        right = ls[mid:]

        merge_sort(left)
        merge_sort(right)
        
        i = j = k = 0
        
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                ls[k] = left[i]
                i += 1
            else:
                ls[k] = right[j]
                j += 1 
            k += 1
        
        while i < len(left):
            ls[k] = left[i]
            i += 1
            k += 1
        
        while j < len(right):
            ls[k] = right[j]
            j += 1
            k += 1

if __name__=='__main__':
    import time
    import numpy as np
    ls = np.random.randint(0, 10000, size=1000)
    x = time.perf_counter()
    merge_sort(ls)
    y = time.perf_counter()
    print(y-x)
