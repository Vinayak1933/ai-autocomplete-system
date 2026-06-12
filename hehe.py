# stack = []
# top = -1
# def push ( x ) :
#     global top
#     stack . append ( x )
#     top += 1
# def pop () :
#     global top
#     if top == -1:
#         raise Exception (" Underflow ")
#     val = stack [ top ]
#     stack [ top ] = None
#     top -= 1
#     return val
# push (4) ; push (6) ; push (8)
# print ( pop () )
# print ( pop () )





def reverse_lines ( lines ) :
    S = []
    for line in lines :
        S . append ( line )
    result = []
    while S :
        result . append ( S . pop () )
    return result

lines = [" first ", " second ", "third "]
print ( reverse_lines ( lines ) )