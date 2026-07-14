def min_op(s: str)->int:
    if not s:
        return 0
    
    char_bits = {}
    curr_bit = 1
    for char in s:
        if char not in char_bits:
            char_bits[char] = curr_bit
            curr_bit<<=1

    memo = {}

    def find_long_subs(idx,mask,last_char):
        if idx == len(s):
            return 0
        
        state = (idx, mask, last_char)
        if state in memo:
            return memo[state]
        
        max_len = find_long_subs(idx+1,mask,last_char)

        curr_char = s[idx]
        curr_bit = char_bits[curr_char]

        if curr_char == last_char:
            curr_len = 1 + find_long_subs(idx+1,mask,curr_char)
            if current_len > max_len:
                max_len = current_len
        elif not (mask & curr_bit):
            # Start a new group (only if this character hasn't been grouped before)
            current_len = 1 + find_long_subs(idx + 1, mask | curr_bit, curr_char)
            if current_len > max_len:
                max_len = current_len
                
        # Save the result before returning
        memo[state] = max_len
        return max_len

    longest_valid_subseq = find_long_subs(0, 0, "")
    return len(s) - longest_valid_subseq
