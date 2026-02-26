import re
def check(text):
    valid = []
    pattern = r"^[A-Za-z0-9][A-Za-z0-9._]*@[A-za-z]+\.[A-Za-z]{2,4}$"
    #pattern = r"(?P<user_name>[a-zA-Z0-9_.]+)@(?P<domain>[a-zA-Z]+\.com)"
    #r"(?P<user_name>[a-zA-Z0-9_.]+)@(?P<domain>[a-zA-Z]+\.com)"
    for t in text:
        if re.match(pattern, t):
            valid.append(t)

    return valid



text = ["student123@gmail.com", "teacher.name@soa.edu", "abc.xyz@abc.in", "xyz#12@abc.com", "bad@1n.com"]
print(check(text))