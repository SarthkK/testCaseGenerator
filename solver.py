def solve(arr):
    largest = -1
    secLargest = -1
    for i in arr:
        if i > largest:
            secLargest = largest
            largest = i
        elif i > secLargest and i < largest:
            secLargest = i
    return secLargest