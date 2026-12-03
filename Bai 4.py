def kiem_tra_ky_dieu(n):
    if n <= 0:
        return False
    elif n == 1:
        return True
    elif 1<n<=10:
        return False
    else:
        while n >= 10:
            tong = 0
            while n > 0:
                tong += n % 10
                n //= 10
            n = tong
        return n == 1
