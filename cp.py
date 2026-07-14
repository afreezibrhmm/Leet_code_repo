def max_vowels(arr,k):
    vowels="aeiou"
    count = 0
    max_count = 0
    for i in range(k):
        if arr[i] in vowels:
            count+=1
        if arr[i-k] in vowels:
            count+=1  
        max_count=max(max_count,count)

#testing
if __name__ == "__main__":
    print("Testing Maximum Vowel Substring...")
    
    assert max_vowels("abciiidef", 3) == 3, "Failed Example 1"
    assert max_vowels("leetcode", 3) == 2, "Failed Example 2"
    assert max_vowels("rhythm", 2) == 0, "Failed Example 3 (No vowels)"
    assert max_vowels("aeiou", 5) == 5, "Failed All Vowels case"
    assert max_vowels("a", 1) == 1, "Failed Single Character case"
    
    print("All tests passed! Ready to submit.")   


        

