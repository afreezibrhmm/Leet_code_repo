def max_sum(arr,k):
    if not arr or k <=0 or k>len(arr):
        return 0
    
    w_sum =0
    for i in range(k):
        w_sum +=arr[i]
        
    max_sum = w_sum

    for i in range(k,len(arr)):
        w_sum = w_sum +arr[i]-arr[i-k]

        if w_sum>max_sum:
            max_sum = w_sum
        
    return max_sum

if __name__ == "__main__":
    print("Testing:")
    assert max_sum([2, 1, 5, 1, 3, 2], 3) == 9, "Failed sample case"
    assert max_sum ([1, 9, -1, -2, 7, 3, -1, 2], 4) == 13, "Failed negative numbers"
    
    
    assert max_sum ([1, 2, 3], 3) == 6, "Failed exact array length"
    assert max_sum([5], 1) == 5, "Failed single element"
    assert max_sum([1, 2], 5) == 0, "Failed k larger than array"
    
    print("All tests passed!")
