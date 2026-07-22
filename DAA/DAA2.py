import time

# ------------------------------
# Naive String Matching Algorithm
# ------------------------------
def naive_search(text, pattern):
    n = len(text)
    m = len(pattern)
    positions = []

    for i in range(n - m + 1):
        if text[i:i + m] == pattern:
            positions.append(i)

    return positions


# ------------------------------
# Rabin-Karp Algorithm
# ------------------------------
def rabin_karp(text, pattern, d=256, q=101):
    n = len(text)
    m = len(pattern)
    positions = []

    h = pow(d, m - 1) % q
    p = 0
    t = 0

    # Initial hash values
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                positions.append(i)

        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q

            if t < 0:
                t += q

    return positions


# ------------------------------
# KMP Algorithm
# ------------------------------
def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m

    length = 0
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    n = len(text)
    m = len(pattern)

    lps = compute_lps(pattern)
    positions = []

    i = 0
    j = 0

    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1

        if j == m:
            positions.append(i - j)
            j = lps[j - 1]

        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return positions


# ------------------------------
# Performance Comparison
# ------------------------------
text = "ABABDABACDABABCABABABABCABAB"
pattern = "ABABCABAB"

# Naive
start = time.perf_counter()
naive_result = naive_search(text, pattern)
naive_time = time.perf_counter() - start

# Rabin-Karp
start = time.perf_counter()
rk_result = rabin_karp(text, pattern)
rk_time = time.perf_counter() - start

# KMP
start = time.perf_counter()
kmp_result = kmp_search(text, pattern)
kmp_time = time.perf_counter() - start


# ------------------------------
# Results
# ------------------------------
print("Text:", text)
print("Pattern:", pattern)

print("\nNaive Search")
print("Positions:", naive_result)
print("Execution Time: {:.8f} seconds".format(naive_time))

print("\nRabin-Karp Search")
print("Positions:", rk_result)
print("Execution Time: {:.8f} seconds".format(rk_time))

print("\nKMP Search")
print("Positions:", kmp_result)
print("Execution Time: {:.8f} seconds".format(kmp_time))