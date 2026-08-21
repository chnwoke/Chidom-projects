#return the even number on the setcomprehension

number = {1,2,3,4,5,6,7,8,9}
even_number = {x for x in number if x%2 == 0}
print(even_number)

# return odd number on this set
number = {1,2,3,4,5,6,7,8,9}
odd_number = {x for x in number if x%2 != 0}
print(odd_number)

#square the set
# #####################
numbers = range(10)
result= {x**2 for x in numbers}
# #####################
numbers = range(10)
result= {x**2 for x in numbers}
square = {x *x for x in range(5)}
print(square)

#change the following set to an uppercase
set = {"white", "pink", "red"}
uppercase = {sets.upper() for sets in set}
print(uppercase)

#filtering data
number = {1,2,3,4,5}
result ={x for x in number if x < 5}
print(result)

# #####################
numbers = range(10)
result= {x**2 for x in numbers if x %2 == 0}
print(result)
