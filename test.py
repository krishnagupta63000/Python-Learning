# num = [1, 2, 4, 5]
# print(sum(num))

# for i in range (3):
#     for j in range (3):
#         if i == j:
#             break
#         else:
#             print("Inner Completed for i =", i)
#     print("Outer continues, i =", i)



# a = 256
# b = 77
# print(a & b)
# print(a | b)
# print(a ^ b)
# print(~a)


# x = 6
# y = 3
# if x % y == 0 or x // y == 2 and x * y > 20:
#     print("True Branch")
# else:
#     print("False Branch")


# x = 0.1
# total = 0
# for i in range(10):
#     total += x
# if total == 1.0:
#     print("Exact")
# elif total > 1.0:
#     print("Slightly Over")
# else:
#     print("Slightly Under")
# print(total)


# x = -2**2
# if not x > 0:
#     if x == -4:
#         if not (-x == 4):
#             print("A")
#         else:
#             print("B")
#     else:
#         print("C")
# elif x == 4:
#     print("D")
# else:
#     print("E")


# for row in range (1,6):
#     for pos in range(1,row+1):
#         if pos == 1 or pos == row:
#             print("D", end = " ")
#         elif(row + pos) % 2 == 0:
#             print("R", end = " ")
#         else:
#             print("Y", end = " ")
#     print()


# str = input()
# vowels = 0
# consonants = 0
# space = 0
# digits = 0
# for ch in str :
#     if ch in "AEIOUaeiou":
#         vowels += 1
#     elif (ch == " "):
#         space += 1
#     elif (ch>"0" and ch<"9"):
#         digits += 1
#     else:
#         consonants += 1
# print("Vowels:", vowels)
# print("Consonants:", consonants) 
# print("Digits:", digits)
# print("Spaces:", space)



# for i in range (5):
#     for j in range (i+1):
#         print("*", end= " ")
#     print()

              
# for i in range(5, 0, -1):
#     for j in range (i):
#         print("*", end=" ")
#     print()


# for i in range (4):
#     for j in range (1, 5):
#         print(j, end=" ")
#     print()

# n = int(input("Enter N: "))
# for i in range (n):
#     for j in range (n):
#         print("*", end=" ")
#     print()


# for i in range (4):
#     for j in range (4):
#         print(chr(65+j), end=" ")
#     print()

# num = 1
# for i in range (3):
#     for j in range (3):
#         print(num, end=" ")
#         num += 1
#     print()



# for i in range(4):
#     num = 1
#     for j in range (4):
#         print(num, end = " ")
#         num += 1
#     print()


# n = 65
# for i in range (3):
#     for j in range (3):
#         print(chr(n), end = " ")
#         n += 1
#     print()

# n = int(input("Enter N: "))
# for i in range (n):
#     for j in range (i+1):
#         print("*", end = " ")
#     print()


# n = 1
# for i in range (4):
#     for j in range (i+1):
#         print(i+1, end = " ")
#     print()

# for i in range (5):
#     for j in range (i+1):
#         print(chr(i+65), end = " ")
#     print()


# for i in range(4):
#     n = 1
#     for j in range (i+1):
#         print(n, end = " ")
#         n += 1
#     print()

# for i in range (4):
#     for j in range (i+1, 0, -1):
#         print(j, end=" ")
#     print()

# n = 1
# for i in range (4):
#     for j in range (i+1):
#         print(n, end = " ")
#         n += 1
#     print()


# n = 65
# for i in range (4):
#     for j in range (i+1):
#         print(chr(n), end = " ")
#         n += 1
#     print()


# n = 65
# for i in range (4):
#     n += 1
#     for j in range (i+1, 0, -1):
#         print(chr(n-1), end = " ")
#         n +=1 
#     print()


# n = 0
# for i in range (4):
#     for j in range (i):
#         print(" ", end = " ")
#     n += 1
#     for j in range (4-i):
#         print(n, end = " ")
#     print()



# n = int(input())
# print()
# for i in range (n):
#     d = 1
#     for j in range (i+1):
#         print(d, end = " ")
#         d += 1
#     print()



# n = int(input())
# print()
# i = 0
# while (i<n):
#     j = 0
#     d = 1
#     while (j < (i+1)):
#         print(d, end = " ")
#         d += 1
#         j += 1
#     i += 1
#     print()


# n = int(input())
# print()
# for i in range (n):
#     for j in range (n-i):
#         print("*", end = " ")
#     print()


# n = int(input())
# i = 0
# while (i<n):
#     j = 0
#     while(j < (n-i)):
#         print("*", end = " ")
#         j += 1
#     i += 1
#     print()


# n = int(input())
# for i in range (4):
#     for j in range (4 - i):
#         print(" ", end = " ")
#     for j in range (i+1):
#         print("*", end = " ")
#     print()


# n = int(input())
# i = 0
# while (i<n):
#     j = 0
#     while (j<(n-i)):
#         print(" ", end = " ")
#         j += 1
#     j = 0
#     while (j < (i+1)):
#         print("*", end = " ")
#         j += 1
#     i+=1 
#     print()


# for i in range(4):
#     for j in range (4-i-1):
#         print(" ", end = " ")
#     n = 1 
#     for j in range (i+1):
#         print(n, end = " ")
#         n += 1
#     for j in range (i):
#             print(n, end = " ")
#             n += 1
#     print()



# for i in range(4):
#     for j in range (3-i):
#         print(" ", end = " ")
#     for j in range (i+1):
#         print("*", end = " ")
#     for j in range (i):
#          print("*", end = " ")
#     print()

# n = 0
# for i in range (4):
#     n += 1
#     for j in range (4-n):
#         print(" ", end = " ")
#     for j in range (n):
#         print(n, end = " ")
#     print()


# n = 1
# for i in range (4):
#     for j in range(i+1):
#         print(n, end = " ")
#         n += 1
#     print()

# for i in range(4):
#     for j in range (i+1):
#         print("*", end = " ")
#     print()

# for k in range (4):
#     print()
#     print()
#     for i in range (6):
        
#         for j in range (7):
#             if (i == 0 and j % 3 != 0) or (i == 1 and j % 3 == 0) or (i - j == 2) or (i + j == 8):
#                 print('*', end = " ")
#             else:
#                 print(" ", end = " ")
#         print()
#     print(end = " ")


# s = input()
# char = 0
# digits = 0
# spaces = 0
# sp_char = 0
# for ch in s:
#     if ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz":
#         char += 1
#     elif ch == " ":
#         spaces += 1
#     elif ch in "1234567890":
#         digits += 1
#     else:
#         sp_char += 1
# print()
# print("char: ", char)
# print("spaces: ", spaces)
# print("digits: ", digits)
# print("special: ", sp_char)



# s = "PROGRAMMING"
# for i in range(len(s)):
#     if (i % 2 == 0):
#         print(s[i], end = " ")

# ch = "PROGRAMMING"
# rev = ""
# for i in ch:
#     rev = i + rev
# print(rev)

# ch = "Programing"
# for i in range (len(ch)-1, 0, -1):
#     print(ch[i-1], end = "")


# for i in range (5):
#     for j in range (5):
#         print("*", end = " ")
#     print()

# for i in range (5):
#     for j in range (5):
#         if (i == 0 or i == 4 or j == 0 or j == 4):
#             print("*", end = " ")
#         else: 
#             print(" ", end = " ")
#     print()

# for i in range (4):
#     for j in range (4-i):
#         print(" ", end = "")
#     for j in range (4):
#         print("*", end = " ")
#     print()

# for i in range (5):
#     for j in range (4-i):
#         print("", end = " ")
#     for j in range (5):
#         if (i == 0 or i == 4 or j == 0 or j == 4):
#             print("*", end = " ")
#         else:
#             print(" ", end =" ")
#     print()


# for i in range (5):
#     for j in range (i):
#         print(" ", end = "")
#     for j in range (5):
#         print("*", end = " ")
#     print()

# for i in range (5):
#     for j in range (i):
#         print(" ", end = "")
#     for j in range (5):
#         if (i == 0 or i == 4 or j == 0 or j == 4):
#             print("*", end = " ")
#         else:
#             print(" ", end = " ")
#     print()


# for i in range (5):
#     for j in range (i + 1):
#         print("*", end = " ")
#     print()

# for i in range (5):
#     for j in range (i + 1):
#         if (j == 0 or j == i or i == 4 ):
#             print("*", end = " ")
#         else:
#             print(" ", end = " ")
#     print()


# for i in range (5):
#     for j in range (4-i):
#         print(" ", end = " ")
#     for j in range (i+1):
#         print("*", end = " ")
#     print()

# for i in range (5):
#     for j in range (4-i):
#         print(" ", end = " ")
#     for j in range (i + 1):
#         if (i == 4 or j == 4-i or j == 4):
#             print("*", end = "")
#         else:
#             print(" ", end = "")
#     print()

# WAP to count number of digits in a number.

# n = int(input("Enter a number: "))

# count = 0

# while n > 0:
#     n = n // 10
#     count += 1

# print("Number of digits =", count)


# marks = [76, 67, 90, 69, 58]
# total = 0
# # for m in marks:
# #     total += m
# # print(total/len(marks))
# for i in range (len(marks)):
#     total += marks[i]
# print(total)


# marks = [76, 67, 90, 69, 58]
# max = 0
# for m in marks:
#     if (m>max):
#         max = m 
# print(max)

# marks = [76, 67, 90, 69, 58]
# marks.append(65)
# marks.insert(1, 82)
# marks.remove(69)
# marks.sort()
# marks.reverse()
# for m in marks:
#     if(m<75):
#         marks.append(m)
#         print(marks) 
     
# for i in range (5):
#     for j in range(5-i):
#         print("*", end = " ")
#     print()

# for i in range (10):
#     for j in range (i):
#         print(" ", end = '')
#     for j in range (10-i):
#         print("*", end = " ")
#     print()

# n = 1
# for i in range (4):
#     for j in range (i+1):
#         print(n, end = " ")
#         n += 1
#     print()


# n = 0
# for i in range (4):
#     for j in range (i):
#         print(" ", end = " ")
#     n += 1
#     for j in range (4-i):
#         print(n, end = " ")
#     print()


# s = int(input("\t\tEnter N: \n"))
# for i in range (s):
#     for j in range (s-i):
#         print(" ", end = " ")
#     n = 1
#     for j in range (i+1):
#         print(n, end = " ")
#         n+= 1
#     for j in range (i):
#         print(i, end = " ")
#         i -= 1
#     print()

# l = []
# for i in range (5):
#     s = input("Enter Fruit name: ")
#     l.append(s)
# print(l)

# l = []
# for i in range (5):
#     m = int(input("Enter Marks: "))
#     l.append(m)
# print(l)


# print("My name is krishna")


# HindiToEnglish = {
#     "Kambal" : "Blanket", 
#     "Pehela" : "First", 
#     "Dusra" : "Second"
# }

# print(HindiToEnglish["Pehela"])

# s = set()
# for i in range (8):
#     n = int(input("Enter Number : "))
#     s.add(n)

# print(s)

# WAP to calculate product of digits of a number.
# n = int(input("Enter a number: "))
# product = 1

# while n > 0:
#     digit = n % 10
#     product = product * digit
#     n = n // 10

# print("Product of digits:", product)

# WAP to enter a number and print its reverse.

# n = int(input("Enter a number: "))
# rev = 0

# while n > 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n // 10

# print("Reverse:", rev)

# WAP to check whether a number is palindrome or not.

# n = int(input("Enter a number: "))
# temp = n
# rev = 0

# while n > 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n // 10

# if temp == rev:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# WAP to enter a number and print it in words.
# num = input("Enter a number: ")

# words = ["Zero", "One", "Two", "Three", "Four",
#          "Five", "Six", "Seven", "Eight", "Nine"]

# for digit in num:
#     print(words[int(digit)], end=" ")

# for i in range (5):
#     for j in range (5):
#         print("1", end = " ")
#     print()



'''for i in range (6):
    for j in range (7):
        if (i == 0 and j % 3 != 0) or (i == 1 and j % 3 == 0) or ( i - j == 2) or (i + j == 8):
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()'''


# for i in range(5):
#     for j in range(i+1):
#         if (i%2==0):
#             print(1, end = " ")
#         else:
#             print(0, end = " ")
#     print()


# for i in range (5):
#     for j in range (i+1):
#         if ((i+j)%2 == 0):
#             print(1, end = " ")
#         else:
#             print(0, end = " ")
#     print()

# n = 0
# for i in range (5):
#     n += 1
#     for j in range (i+1):
#         print(n, end = " ")
#     print()


# n = 5
# for i in range (5):
#     for j in range (5-i):
#         print(n, end = " ")
#     n -= 1
#     print()


# n = 1
# for i in range (5):
#     for j in range (5-i):
#         print(n, end = " ")
#     n += 1
#     print()


# n = 5
# for i in range(5):
#     for j in range(i+1):
#         print(n, end = " ")
#     n -= 1
#     print()


# for i in range (5):
#     n = 1
#     for j in range(i+1):
#         print(n, end = " ")
#         n += 1
#     print()

# for i in range(5):
#     n = 1
#     for j in range(5-i):
#         print(n, end = " ")
#         n += 1
#     print()

# n = 0
# for i in range(5):
#     n += 1
#     for j in range(i+1):
#         print(n, end = " ")
#     print()


# for i in range(5):
#     n = 5
#     for j in range(i+1):
#         print(n, end = " ")
#         n -= 1
#     print()


# for i in range (5):
#     n = 5
#     for j in range(5-i):
#         print(n, end = " ")
#         n -= 1
#     print()

# n = 5
# for i in range (5):
#     for j in range(i+1):
#         print(n , end = " ") 
#         j += 1
#     print()


# def greatest(a, b, c):
#     if (a>b):
#         if (a>c):
#             print(f'A is Greatest')
#         else:
#             print(f'C is Greatest')

#     else:
#         if (b>c):
#             print("B is Greatest")
#         else:
#             print("C is Greatest")
# greatest(10, 21, 30)


# def calTofah(c):
#     f = (9/5)*c + 32
#     return f
# c = float(input("Enter temp in Cal: "))
# print(calTofah(c))

# Q1, 
# a = list(map(int, input().split()))
# t = tuple(a)
# print("tuple:", t)
# print("Length:", len(t))
# count = 0
# for i in t:
#     if i == 3:
#         count += 1
# print("Count of 3:", count)
# for i in range(len(t)):
#     if t[i] == 3:
#         print("First index of 3:", i)
#         break


# def count_vowels(s):
#     count = 0
#     for i in s:
#         if i in "aeiou":
#             count += 1
#     return count
# s = input().lower()
# print("Vowels:", count_vowels(s))

# Q4
# word = input()
# count = {}
# for letter in word:
#     if letter not in count:
#         count[letter] = 0
#     count[letter] += 1
# print(count)
# print(type(count))

# Q5
# def SI(p, r, t=1):
#     return (p*r*t)/100
# p = int(input())
# r = int(input())
# print("1 year:", SI(p , r))
# print("3 years: ", SI(p, r, 3))

# q6
# def get_grade(marks):
#     if (marks < 100 and marks >= 80):
#         return "A"
#     elif (marks >= 60):
#         return "B"
#     elif(marks >= 40):
#         return "C"
#     else:
#         return 'F'
# grade_count = {}
# n = int(input())
# for i in range(n):
#     s , marks = input("enter name and marks: ").split()
#     marks = int(marks)
#     grade = get_grade(marks)
#     print(f'{s}: {get_grade(marks)}')
#     if grade not in grade_count:
#         grade_count[grade] = 0
#     grade_count[grade] += 1
# print("Grade Count:")
# print(grade_count)


# s = list(map(int, input().split()))
# even = []
# odd = []
# for i in s:
#     if (i%2==0):
#         even.append(i)
#     else:
#         odd.append(i)
# print(even)
# print(odd)


# s = input().split()
# wickets = 0
# total = 0
# boundaries = 0
# runsPerOver = 0
# over = []
# count = 0
# for i in s:
#     if (i == "W"):
#         wickets += 1
#     else:
#         i = int(i)
#         total += i
#         if (i == 4 or i == 6):
#             boundaries += 1
#     count += 1
#     if count == 6:
#         over.append(runsPerOver)
#         runsPerOver = 0
#         count = 0
# if count > 0:
#     over.append(runsPerOver)

# print("Total runs:", total)
# print("Wickets:", wickets)
# print("Boundaries:", boundaries)
# print("Runs per over:", runsPerOver)


# s = "JKLU"
# reversed_text = s[::-1]
# print(reversed_text)


# t = list(input().split())
# largest = t[0]
# for i in t:
#     if len(i) > len(largest):
#         largest = i
# print(largest)


s = list(input().split())
