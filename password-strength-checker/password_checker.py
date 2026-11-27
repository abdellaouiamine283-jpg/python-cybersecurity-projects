def check_pass(pwd):
    score = 0
    
    has_lower = False
    has_upper = False
    has_num = False
    has_sym = False

    if len(pwd) >= 12:
        score = score + 1

    for ch in pwd:
        if ch.islower():
            has_lower = True
        elif ch.isupper():
            has_upper = True
        elif ch.isdigit():
            has_num = True
        else:
            has_sym = True

    if has_lower:
        score += 1
    if has_upper:
        score += 1
    if has_num:
        score += 1
    if has_sym:
        score += 1

    if score <= 2:
        status = "bruh that weak"
    elif score <= 4:
        status = "still nah"
    else:
        status = "that good thank you"

    return score, status


# test
p = input("enter password: ")
s, st = check_pass(p)
print("score:", s, "/ 5")
print("status:", st)