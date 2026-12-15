"""Sum of divisors for up to 128 integers below 2^62.

Small factors (with exponents) come out by trial division with the primes
below 1000. A leftover is recognised as prime by the deterministic
Miller-Rabin bases known to decide every number below 2^64, split at once
when it is a perfect square (exact integer root, never a float), and
otherwise split by Pollard's rho with Brent's cycle search and gcds batched
128 steps at a time. A cycle that closes without a factor is retried with a
fresh polynomial constant, so no single unlucky constant can stall a run.
Sigma is then the product of (p^(e+1) - 1) / (p - 1) over the factorisation,
in exact Python integers of any size.
"""

import os
import sys
from math import gcd, isqrt


def _primes_below(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes(len(sieve[i * i :: i]))
    return [i for i, marked in enumerate(sieve) if marked]


SMALL = _primes_below(1000)
# Decides primality for every n < 2^64; our inputs stay below 2^62.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1  # exponent of 2 dividing n - 1
    d >>= s
    for a in BASES:
        a %= n
        if not a:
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


def rho(n):
    """A nontrivial factor of composite n, by Brent's variant of rho."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = c + 1
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1 and r <= 1 << 21:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:  # the batch caught both factors: walk it back singly
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if 1 < g < n:
            return g
        c += 2  # this constant cycled shut; try the next one


def sigma(x):
    total = 1
    n = x
    for p in SMALL:
        if p * p > n:
            break
        if n % p == 0:
            term = 1
            power = 1
            while n % p == 0:
                n //= p
                power *= p
                term += power
            total *= term
            if n == 1:
                return total
    if n == 1:
        return total
    # Leftover (no factor < 1000): split until every part is prime.
    factors = {}
    stack = [n]
    prime, split = is_prime, rho  # locals, not global lookups
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if prime(m):
            factors[m] = factors.get(m, 0) + 1
            continue
        root = isqrt(m)
        if root * root == m:
            stack.append(root)
            stack.append(root)
            continue
        d = split(m)
        stack.append(d)
        stack.append(m // d)
    for p, e in factors.items():
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def solve(data):
    numbers = data.split()
    if not numbers:
        return ""
    count = int(numbers[0])
    cache = {}  # repeated inputs are factored only once
    get, compute = cache.get, sigma
    lines = []
    for token in numbers[1 : 1 + count]:
        x = int(token)
        value = get(x)
        if value is None:
            value = cache[x] = compute(x)
        lines.append(str(value))
    return "\n".join(lines) + "\n" if lines else ""


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if not names:  # local testing: read stdin, print the answers
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(names):
        with open(os.path.join(in_dir, name), "rb") as handle:
            result = solve(handle.read())
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as handle:
            handle.write(result)


if __name__ == "__main__":
    main()
