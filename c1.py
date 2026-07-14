def two_sum(arr: list,desired: int)->list:

    arr = [1,2,3,6,7,8]
    left = 0
    right = len(arr)-1

    while left<right:
        curr_sum = arr[left]+arr[right]
        if curr_sum == desired:
            return [left,right]
        elif curr_sum<desired:
            left+=1
        else:
            right-=1
        
    return[]
if __name__ == "__main__":
    print("Testing Two-Pointer Logic...")
        
    assert two_sum([2, 7, 11, 15], 9) == [0, 1], "Failed base case"
    assert two_sum([1, 2, 3, 4, 6], 6) == [1, 3], "Failed inner elements case"
    assert two_sum([-1, 0, 2, 5], 1) == [0, 2], "Failed negative numbers case"
    assert two_sum([1, 2], 5) == [], "Failed missing target case"
        
    print("All tests passed!")