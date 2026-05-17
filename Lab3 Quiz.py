def passwordchanger():
    pass1 = str(input("Enter new password: "))
    pass2 = str(input("Re- enter password: "))
    length = False
    lcase = False
    ucase = False
    digit = False
    if pass1 != pass2:
        return "Passwords must match"
    else:
        if len(pass1) >= 8:
            length = True
        if ( "a"or"b"or"c"or"d"or"e"or"f"or"g"or"h"or"i"or"j"or"k"or"l"or"m"or"n"or"o"or"p"or"q"or"r"or"s"or"t"or"u"or"v"or"w"or"x"or"y"or"z" in pass1):
            lcase = True
        if ( "A"or"B"or"C"or"D"or"E"or"F"or"G"or"H"or"I"or"J"or"K"or"L"or"M"or"N"or"O"or"P"or"Q"or"R"or"S"or"T"or"U"or"V"or"W"or"X"or"Y"or"Z" in pass1):
            ucase = True
        if ( "0"or"1"or"2"or"3"or"4"or"5"or"6"or"7"or"8"or"9"in pass1):
            digit = True
        
    if (length and lcase and ucase and digit) == True:
        return "Password changed successfully"
    else:
        return "Password not complex enough"

print(passwordchanger())
