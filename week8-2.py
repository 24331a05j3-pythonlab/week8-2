data = [(1, 10), (2, 5), (3, 7)]
def last(t):
    return t[1]
data.sort(key=last)
print(data)