# def minion_game(string):
#     vowels = 'AEIOU'
#     stuart_score = 0
#     kevin_score = 0
#     length = len(string)
#
#     for i in range(length):
#         # Calculate how many substrings start at this index
#         score = length - i
#
#         if string[i] in vowels:
#             kevin_score += score
#         else:
#             stuart_score += score
#
#     if stuart_score > kevin_score:
#         print(f"Stuart {stuart_score}")
#     elif kevin_score > stuart_score:
#         print(f"Kevin {kevin_score}")
#     else:
#         print("Draw")
#
#
# if __name__ == '__main__':
#     s = input()
#     minion_game(s)
# value=list(map(int,input().split()))
# print(value)
# import sys
# R, C=map(int,sys.stdin.readline().split())
# print(R)
# print(C)
from unittest.util import sorted_list_difference

# data=[[1,2,3,4],[4,5,6,7],[12,13,14,15]]
#
# for row in data:
#     print(*row)

# def add(n):
#     return n*(n+1)//2
# def add2(n):
#     sum=0
#     for i in range(1,n+1):
#         sum=sum+i
#     return sum



#
# n=100201010
# print("Sum with function is {}".format(sum(n)))
# print("Sum with add1 is {}".format(add(n)))
# print("Sum with add1 is {}".format(add2(n)))

# n = int(input())
# arr = sorted(map(int, input().split()))
# print(arr[-2])
data_list=[["Harsh",51],["Beria",-50],["Varun",-50],["Kakunami",-50],["Vikas",-50]]
# data_list=[]
# for _ in range(int(input())):
#         name = input()
#         score = float(input())
#         data_list.append([name,score])
# data_list.sort(key=lambda x:x[1])
unique_marks = sorted(set(mark for name, mark in data_list))
if len(unique_marks) >=2:
    second_lowest_val = unique_marks[1]
    names = [name for name, mark in data_list if mark == second_lowest_val]

    for name in sorted(names):
        print(name)
# second=data_list[2][1]
# name_list=[]
# for x in data_list:
#     if x[1] == second:
#         name_list.append(x[0])
#
# name_list.sort()
# for i in name_list:
#     print(i)





