s = 'django'

print(s[0])

print(s[-1])

print(s[:4])

print(s[1:4])

print(s[4:])

print(s[::-1])

l = [3,7,[1,4,'hello']]

l[2][2] = 'Goodbye'
print(l)

print("hello world by all")

d1 = {'simple key': 'hello world'}
print(d1['simple key'])

d2 = {'k1': {'k2': 'Hello world'}}
print(d2['k1']['k2'])

d3 = {'k1':[{'nest_key':['this is deep',['Hello']]}]}
print(d3['k1'][0]['nest_key'][1][0])

mylist = [1,1,1,1,1,2,2,2,3,3,3,4,4,4,5,5,5]
print(set(mylist))

age = 5
name = "sammy"

print("my dog name is {b} and he is {a} year old!".format(a=age,b=name))