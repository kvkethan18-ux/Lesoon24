input('Set bit - OR returns it ON. Press enter')
print('  5=', bin(5)[2:])
print('5 | 2 =', 5 | 2, 'binary = ', bin(5 | 2)[2:])


input('zero  a bit - AND turns it off. press enter')
print('  7 =', bin(7)[2:])
print('7 & 5 =', 7 & 5, 'binary = ', bin(7 & 5)[2:])

n = int(input('enter a number try four or six:  '))
guess = input("is it a power of 2? (yes/no)")
input('power of 2 only one bit is on. press enter')
if n > 0 and (n & (n - 1)) == 0:
    print(n, 'binary:  ', bin(n)[2:], 'power of 2, your guess:  ', guess)
else:
    print(n, 'binary:  ', bin(n)[2:], 'not power of 2, your guess:  ', guess)