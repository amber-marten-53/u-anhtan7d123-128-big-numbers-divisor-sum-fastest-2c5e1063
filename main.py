import os
from math import gcd, isqrt

_MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _sieve(limit):
    flags = bytearray(b"\x01") * limit
    flags[0] = flags[1] = 0
    i = 2
    while i * i < limit:
        if flags[i]:
            start = i * i
            flags[start::i] = b"\x00" * (((limit - 1 - start) // i) + 1)
        i += 1
    return [i for i in range(2, limit) if flags[i]]


PRIMES = _sieve(1000)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            q = 1
            ys = y
            while k < r and g == 1:
                ys = y
                lim = 128 if r - k > 128 else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += lim
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        c += 1


def split_factors(n, out):
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        r = isqrt(m)
        if r * r == m:
            before = len(out)
            split_factors(r, out)
            out.extend(out[before:])
            continue
        if is_prime(m):
            out.append(m)
            continue
        d = pollard(m)
        stack.append(d)
        stack.append(m // d)


def sigma(x):
    n = x
    total = 1
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            n //= p
            power = p
            term = 1 + p
            while n % p == 0:
                n //= p
                power *= p
                term += power
            total *= term
    if n > 1:
        fac = []
        split_factors(n, fac)
        fac.sort()
        i = 0
        count = len(fac)
        while i < count:
            p = fac[i]
            j = i + 1
            while j < count and fac[j] == p:
                j += 1
            power = 1
            term = 1
            for _ in range(j - i):
                power *= p
                term += power
            total *= term
            i = j
    return total


def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(ind)[0]
    with open(os.path.join(ind, name), "r") as f:
        data = f.read().split()
    n = int(data[0])
    xs = [int(v) for v in data[1 : n + 1]]
    cache = {}
    answers = []
    for x in xs:
        value = cache.get(x)
        if value is None:
            value = cache[x] = sigma(x)
        answers.append(str(value))
    with open(os.path.join(outd, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
