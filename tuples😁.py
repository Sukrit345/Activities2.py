#create a tuple
tuplex = (2, 3, 4, 8, 5, 6, 7)
print(tuplex)
#tuples are immutable, so you can't add new elements
#using merge of tuples with '+' operator, we can merge two elements to create a new tuple

tuplex = tuplex + (9,)
print(tuplex)

#counts the number of occurences of 50 in the tuple

tuple1 = (50, 40 ,30, 20, 10)
print(tuple1.count(50))

#create a new tuple
tuplex = (1, 2, 4 ,5, 6, 7, 8, 9, 10, 11)
#used tuple[start:stop] the start index is inclusive and the stop index is exclusive
print(tuplex[3:5])
print(tuplex[2:6])
print(tuplex[-1])
print(tuplex[:7])

