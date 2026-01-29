words=input().split()
if not words:
    print("")
else:
    prefix=words[0]
    for w in words:
        while not w.startswith(prefix):
            prefix=prefix[:-1]
            if prefix=="":
                break
    print(prefix)