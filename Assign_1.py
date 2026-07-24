#define fruit and tropical lists
fruits = ['apple', 'banana', 'cherry']
tropical = ['mango', 'pineapple', 'papaya']
#get index 2 printed from fruit list
print (fruits[:2])
#adding item in index 1
fruits.insert(1,"orange")
#club 2 lists
fruits.extend(tropical)
print(fruits)
#adding item to end of list
fruits.append("grapes")
print(fruits)
#print -3 indexed item
print(fruits[-3])
#range print from list
print(fruits[2:5])

#to print all list of fruits
for i in fruits:
    print(i)
  #print fruits list in reverse order
print(fruits[::-1])

#Define variable And check if its in specified range
x = 9
#Check if number is less than 10
if x < 10:
    print ("Number is less than 10and its", x)
#Check if number is less than 25 and 50
elif x < 25:
    print ("Number is between 10 and 25 and its", x)
elif x < 50:
    print("Number between 25 and 50 and its", x)
else:
    print ("Number is greater than 50 and its ", x )
