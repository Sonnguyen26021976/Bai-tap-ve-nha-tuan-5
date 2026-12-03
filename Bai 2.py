def kiem_tra_so_chinhphuong(n):
    for i in range(1,n) :
        if n== i**2:
            return True
            break
    return False
a =int(input())
print(kiem_tra_so_chinhphuong(a))