def kiem_tra_so(n):
    n_goc = n
    a = len(str(n))
    tong = 0
    while n > 0 :
        b = n % 10
        tong = tong + b**a
        n = n // 10
    if tong == n_goc:
        return "Đúng"
    else :
        return "Sai"
s= int(input())
print(kiem_tra_so(s))