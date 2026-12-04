def get_permutations(s):
    if "?" not in s:
        yield s
        return
    for c in "roygbv":
        for p in get_permutations(s.replace("?", c, 1)):
            yield p

def get_minimum_period_with_variables(s) -> int:
    best_score = 999999                
    for p in get_permutations(s):
        best_score = min(best_score, score(p))
    return best_score

def evil_pad_right(width, pad_str, start_str):
    return start_str + (pad_str * ((width // len(pad_str)) + 1))

def is_appropriate_substring(s, substring) -> bool:
    return evil_pad_right(len(s), substring, "").find(s) != -1

def score(s):
    for i in range(1, len(s) + 1):
        if is_appropriate_substring(s, s[:i]):
            return i

def try_permutation(s, perm):
    offset = s.find(perm) % len(perm)
    padded_p = evil_pad_right(len(s), perm, perm[offset:])
    for i in range(len(s)):
        if s[i] != "?" and padded_p[i] != "?" and s[i] != padded_p[i]:
            break
    else:
        return True
    return False

def get_high_collision_permutations(s, x):
    ls = len(s)
    gaps = []
    i = 0
    while i < ls:
        gaps.append(s[i:i+x])
        i += x
    gaps.sort(key=lambda x: x.count("?"))
    return gaps[0:4]

def part1(s):
    if all(x == "?" for x in s):
        return 1
    if s.find("?") != -1:
        return get_minimum_period_with_variables(s)
    return score(s)

def part2(s):
    for i in range(1, len(s)):
        for subset in get_high_collision_permutations(s, i):
            if try_permutation(s, subset):
                return i

with open('i4') as f:
    inp = f.read().strip()

print("Part 1:", sum([part1(line) for line in inp.split("\n")]))
print("Part 2:", part2(inp.replace("\n", "")))
