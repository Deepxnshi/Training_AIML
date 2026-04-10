s = "ABAABBAAABBBAAAABBBB"

result = []
countA = 0
countB = 0

for ch in s:
    if ch == 'A':
        countA += 1
    else:
        countB += 1
    
    if countA == countB and countA != 0:
        result.append('A' * countA + 'B' * countB)
        countA = 0
        countB = 0

print(result)