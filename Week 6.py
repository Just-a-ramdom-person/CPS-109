# # nums = [1,2,3,4,5]
# # def dubs(num):
# #     doubled = [x*2 for x in nums]
# #     return doubled  
# # print(dubs(nums))


# # def squared(n):
# #     sqr = [x**2 for x in range(n+1) if x%2 == 1]
# #     return sqr
# # print(squared(9))


# def grade_results(grades):
#     result = []
#     for i in grades:
#         if i >= 50 and i <= 100:
#             result.append("Pass")
#         elif i >= 0:
#             result.append("Fail")
#         else:
#             result.append("HOW")
#     return result

# print(grade_results([45,72,60,-3,30]))


# word = 'comprehension'
# vowels = [ch for ch in word if ch in 'aeiou']
# print(vowels)

# def uppercase_letters(text):
#     text = text.upper()
# #    return ([ch for ch in text if ch in 'QWERTYUIOPASDFGHJKLZXCVBNM'])
#     return ([ch for ch in text if ch.isalpha()])

# print(uppercase_letters("CPS109 code"))


# def coordinate_pairs(n):
#     return ([(x,y) for x in range(n) for y in range(n)])

# print(coordinate_pairs(4))


print(10%5)
    