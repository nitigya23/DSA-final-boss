def tail_print(n):
    if n==0:
        return
    print(n)
    tail_print(n-1)
tail_print(4)