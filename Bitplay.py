n=52
def bits(n):
    return bin(n)[2:]

# Part1. Set bits and Zero bits

print()
print("set bits and zero bits:")
print("binary value of n:",bits(n))
print("set bits (1s):",bits(n).count("1"))
print("zero bits (0s):",bits(n).count("0"))
print()

# Part2. Counting set bits
print("counting the set bits:")
count,temp=0,n

while temp:
    if temp & 1: count+=1
    temp >>= 1

print("count:",count)
print()

# Part3. First set bit
print("first set bit:")
pos=1
temp=n

while temp:
    if temp & 1: break
    pos+=1
    temp >>=1

print("the position of first set bit:",pos)
print()

# Part4. Building a bit mask
print("building a bit mask:")
for i in range(6):
    print(f"1 << {i} = {1<<i:2d} -> {bits(1<<i)}")

print()

# Part5. Check if Nth bit is set
print("to check if the nth bit is a set")

for bit in range(1,7):
    result="SET" if n & (1 << (bit - 1)) else "NOT SET"
    print(f"bit {bit}", result)