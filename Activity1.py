tuple1 = (1, True, 3.14, "hello")
print(tuple1)

print(tuple1[1])

#concatenation
tuple1 = tuple1 + ("world", )
print(tuple1)

#counting
tuple2 = (1, 1, 23, 33, 23, 4, 1, 4, 4)
print(tuple2.count(23))

#slicing
print(tuple2[2:5])

#Initiale value = 0
print(tuple2[:5])