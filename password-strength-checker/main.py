from password_checker import check_pass

print("====================")
print("password checker v1")
print("====================")

pwd = input("enter password: ")

score, status = check_pass(pwd)

print("")
print("result ->", status)
print("points:", score, "out of 5")
print("done!")