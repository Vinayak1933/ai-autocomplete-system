# print ("Question 1 : ")
# def bubble_sort ( A ) :
#     n = len( A )
#     for i in range ( n - 1) :
#         for j in range ( n - 1 - i ) :
#             if A [ j ] > A [ j + 1]:
#                 A [ j ] , A [ j + 1] = A [ j + 1] , A [ j ]
#     return A
# print ( bubble_sort ([3 , 1 , 4 , 1 , 5]) )




# print ("Question 2 : ")
# def bubble_optimised ( A ) :
#     n = len( A )
#     passes = 0
#     for i in range ( n - 1) :
#         swapped = False
#         for j in range ( n - 1 - i ) :
#             if A [ j ] > A [ j + 1]:
#                 A [ j ] , A [ j + 1] = A [ j + 1] , A [ j ]
#                 swapped = True



#         passes += 1
#         if not swapped :
#             break
#     return passes
# print ( bubble_optimised ([1 , 2 , 3 , 4 , 5]) )
# print ( bubble_optimised ([5 , 4 , 3 , 2 , 1]) )




# print ("Question 3 : ")
# def selection_sort ( A ) :
#     n = len( A )
#     for i in range ( n - 1) :
#         min_idx = i
#         for j in range ( i + 1 , n ) :
#             if A [ j ] < A [ min_idx ]:
#                 min_idx = j

#         A [ i ] , A [ min_idx ] = A [ min_idx ] , A [ i ]
#     return A
# print ( selection_sort ([64 , 25 , 12 , 22 , 11]) )



# print ("Question 4 : ")
# def insertion_sort ( A ) :
#     n = len( A )
#     for i in range ( 1 , n ) :
#         key = A [ i ]
#         j = i - 1
#         while j >= 0 and A [ j ] > key :
#             A [ j + 1] = A [ j ]
#             j -= 1
#         A [ j + 1] = key
#     return A
# print ( insertion_sort ([5 , 2 , 4 , 6 , 1 , 3]) )



# print ("Question 5 : ")
# def insertion_sort_count(A):
#     shifts = 0
#     for j in range(1, len(A)):
#         key = A[j]
#         i = j - 1
#         while i >= 0 and A[i] > key:
#             A[i + 1] = A[i]
#             i -= 1
#             shifts += 1
#         A[i + 1] = key
#     return shifts

# shifts_first = insertion_sort_count([1, 2, 3, 4, 5])
# shifts_second = insertion_sort_count([5, 4, 3, 2, 1])


# grand_total_shifts = shifts_first + shifts_second

# print(f"Shifts in first list: {shifts_first}")
# print(f"Shifts in second list: {shifts_second}")
# print(f"Grand total of all shifts: {grand_total_shifts}")



# print ("Question 6 : ")
# def merge (A , p , q , r ) :
#     L = A [ p : q + 1] + [ float ('inf ') ]
#     R = A [ q + 1: r + 1] + [ float ('inf ') ]
#     i = j = 0
#     for k in range (p , r + 1) :
#         if L [ i ] <= R [ j ]:
#             A [ k ] = L [ i ]; i += 1
#         else :
#             A [ k ] = R [ j ]; j += 1

# A = [1 , 3 , 5 , 2 , 4 , 6]
# merge (A , 0 , 2 , 5)
# print ( A )


# print ("Question 7 : ")
# def merge ( A , p , q , r ) :
#     L = A [ p : q + 1] + [ float ('inf ') ]
#     R = A [ q + 1: r + 1] + [ float ('inf ') ]
#     i = j = 0
#     for k in range (p , r + 1) :
#         if L [ i ] <= R [ j ]:
#             A [ k ] = L [ i ]; i += 1
#         else :
#             A [ k ] = R [ j ]; j += 1
# def merge_sort ( A , p , r ) :
#     if p < r :
#         q = ( p + r ) // 2
#         merge_sort ( A , p , q )
#         merge_sort ( A , q + 1, r )
#         merge ( A , p , q , r )

# A = [8 , 3 , 5 , 1]
# merge_sort(A , 0 , 3)
# print (A)
  


# print ("Question 8 : ")
# def partition (A , p , q ) :
#     x = A [ p ]
#     i = p
#     for j in range ( p + 1 , q + 1) :
#         if A [ j ] <= x :
#             i += 1
#             A [ i ] , A [ j ] = A [ j ] , A [ i ]
#     A [ i ] , A [ p ] = A [ p ] , A [ i ]
#     return i
# A = [3 , 8 , 1 , 5 , 2]
# m = partition (A , 0 , 4)
# print ( A )
# print ( m )



print ("Question 9 : ")
def partition (A , p , q ) :
    x = A [ p ]; i = p
    for j in range ( p + 1 , q + 1) :
        if A [ j ] <= x :
            i += 1
            A [ i ] , A [ j ] = A [ j ] , A [ i ]
    A [ i ] , A [ p ] = A [ p ] , A [ i ]
    return i
def quick_sort ( A , p , r ) :
    if p < r :
        q = partition ( A , p , r )
        quick_sort ( A , p , q - 1)
        quick_sort ( A , q + 1, r ) 

A = [10 , 7 , 8 , 9 , 1 , 5]
quick_sort ( A , 0 , 5)
print ( A )
      