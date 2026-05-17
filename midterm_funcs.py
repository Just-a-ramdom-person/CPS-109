# --------------------------------------------------------------
# CODING PROBLEMS: 
# --------------------------------------------------------------

'''

Fill in the functions below according to their descriptions. Test
your code by running the file "midterm_tests.py"

Make sure your code compiles before you finish the test, do NOT 
leave syntax errors in your code! This is VERY important.

You don't need to submit on D2L. Just save your code locally. Be
sure to fill in your full name and email below:

FULL NAME: <your name here>
TMU EMAIL: <your email here>

'''

# Q1) 
def roman_to_arabic(rn):
    '''
    rn is a string representing a roman numeral. Your program should convert
    this number to an arabic base-10 integer, and return it. Your function
    only has to work for first 10 roman numerals. If rn is not one of the first
    10 numerals, return None. The first 10 roman numerals are given below:

    I    = 1
    II   = 2
    III  = 3
    IV   = 4
    V    = 5
    VI   = 6
    VII  = 7
    VIII = 8
    IX   = 9
    X    = 10
    '''
    
    if rn == "X":
        return 10
    elif rn == "IX":
        return 9
    elif rn == "VIII":
        return 8
    elif rn == "VII":
        return 7
    elif rn == "VI":
        return 6
    elif rn == "V":
        return 5
    elif rn == "IV":
        return 4
    elif rn == "III":
        return 3
    elif rn == "II":
        return 2
    elif rn == "I":
        return 1
    else:
        return 0
    


# Q2)
def sum_even(n):
    '''
    Assume n is an integer >= 1.
    Return the sum of the integers, between 1-n inclusive, 
    that are even
    '''
    sum = 0
    if n <= 1:
        return 0
    else:
        for i in range(1,n+1):
            if i % 2 == 0:
                sum += i
        return sum
            

# Q3)
def integers_exceed(n):
    '''
    How many consecutive integers, starting at 1, must be
    added before the sum exceeds n?
    For example, if n is 11, we must add 1+2+3+4+5 = 15,
    and therefore the answer is 5.
    '''

    sum = 0
    count = 1
    while sum < n:
        count += 1
        sum += count
    return count


# Q4)
def pyramid_blocks(n, m):
    '''
    Assume n and m are integers >= 1.
    Consider a solid rectangular pyramid, whose base is n-by-m 
    blocks. The layer above is (n-1)-by-(m-1), and so on. The top 
    layer will be n-by-1, or 1-by-m, depending on which dimension 
    reaches 1 first. Assume n and m are integers. Return the number 
    of blocks in the pyramid.
    '''
    
    sum = 0
    sum += (n*m)
    while n != 1 and m != 1:
        n -= 1
        m -= 1
        sum += (n*m)
    return sum
# Q5)
def first_letter(digits):
    '''
    Assume that digits is a string containing numeric digits.
    Returns a string whose corresponding characters are the first 
    letter of each digit.
    For example: '5113' returns 'foot',  since the first letters 
    of five, one, one, three are f, o, o, t.  
    Similarly, '0123456789613' returns 'zottffssensot'.
    '''

    word = ''
    for i in range(len(digits)):
        if digits[i] == "0":
            word += 'z'
        elif digits[i] == "1":
            word += 'o'
        elif digits[i] == "2" or digits[i] == "3":
            word += 't'
        elif digits[i] == "4" or digits[i] == "5":
            word += 'f'
        elif digits[i] == "6" or digits[i] == "7":
            word += 's'
        elif digits[i] == "8":
            word += 'e'
        elif digits[i] == "9":
            word += 'n'
    
    return word


# Q6) 
def deduplicate(s):
    '''
    Assume that s is a string.
    Return a new string that is the same as s, but with consecutive 
    duplicate characters removed. For example, 'feeder' returns 'feder' 
    since it changes the 'ee' to 'e'.
    'boomboomeeraaang' returns 'bombomerang' .
    '''
    if len(s) == 0:
        return ''
    
    new = s[0]
    for i in range(1,len(s)):
        if new[-1] != s[i]:
            new += s[i]
    return new
        
    




        
