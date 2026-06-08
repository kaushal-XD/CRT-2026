def MoveHyphenToFront(s):
    hyphen = ""
    strnew = ""
    for a in s:
        if a != "-":
            strnew += a
            
        else :
            hyphen += a
    return hyphen + strnew

s ="Move-Hyphens-to-Front"
print(MoveHyphenToFront(s))