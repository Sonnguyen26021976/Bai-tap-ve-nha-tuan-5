def kiem_tra_doi_xung(n):
    if n < 0:
        return False
    n_goc = n
    dao = 0
    while n > 0:
        chu_so = n % 10
        dao = dao * 10 + chu_so
        n //= 10
    return dao == n_goc
