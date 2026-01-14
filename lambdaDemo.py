#!/usr/bin/python3

'''
The point of this file is to show you how to use lambda in python to write a function that returns another
function
'''

'''
Lambda functions have the variables before the colon and what the function returns after the colon

plusplus returns **a function** that adds one to a number

Example: 

elephant = plusplus()
# so elephant is a new function ==> lambda x: x+1
x = elephant(3)   # x gets 4


'''
def plusplus():
    return (lambda x: x+1)


'''
addSomeNumber returns a function that takes one variable (x) and adds it to whatever number was passed
in as a parameter. 

Example: 
add5 = addSomeNumber(5)   # so add5 is==> lambda x, num=5: x + num
subtract2 = addSomeNumber(-2)  # so subtract2 is==> lambda x, num=-2: x + num
zebra = addSomeNumber(10) # so zebra is==> lambda x, num=10: x + num
         
*****IMPORTANT*****
Note that the num=numberToAdd is needed to avoid some weird scoping errors that could otherwise
bite you in python later. numberToAdd is the name of the parameter inside of the addSomeNumber function,
but your lambda parameter (that you use to code the stuff after the colon) is called num
*****************

'''
def addSomeNumber(numberToAdd):
    return (lambda x, num=numberToAdd: x + num)


'''
lineFunction takes two parameters called slope and intercept and returns a function that takes just one 
parameter, x, but incorporates the values of slope and intercept without them needing to be a variable in the
new function '''

def lineFunction(slope, intercept):
    return (lambda x, s=slope, i=intercept: s*x + i)


'''
This last function is trying to give you an example of the kind of syntax you need to do in part 3 
of this assignment. But since I don't want to give you the entire answer, I'm going to pretend 
that the equation for the derivative is xVal + 2*yVal + 3*slope + 4*intercept
'''

def sampleTake3constantsNowAndOneVariableLater(xVal, yVal, slope):
    myLambdaFunction = lambda intercept, xx=xVal, yy=yVal, ss=slope: xx + 2*yy + 3*ss + 4*intercept   
    return (myLambdaFunction)




if __name__ == '__main__':
    
    elephant = plusplus()
    print ("elephant is ==> lambda x: x+1")
    for i in range (5):
        print ("\telephant("+str(i)+")=" , elephant(i))
    print()
    
    
    
    add5 = addSomeNumber(5)
    subtract2 = addSomeNumber(-2)
    zebra = addSomeNumber(10)
    
    print("\nadd5 is ==> lambda x, num=5: x + num")
    print("subtract2 is ==> lambda x, num=-2: x + num")
    print("zebra is ==> lambda x, num=10: x + num")
        
    
    for i in range (5):
        print ("\tadd5 of", i, "is", add5(i))
        print ("\tsubtract2 of", i, "is", subtract2(i))
        print ("\tzebra of", i, "is", elephant(i))
    
        
    inchesToCentimeters = lineFunction(2.54, 0)
    celsiusToFahrenheit = lineFunction(9/5, 32)
    
    print("\ninchesToCentimeters is ==> lambda x, s=2.54, i=0: s*x + i")
    print("celsiusToFahrenheit is ==> lambda x, s=9/5, i=32: s*x + i")
    for i in range (0, 25, 5):    
        print ("\tinchesToCentimeters(" + str(i) + ") is", inchesToCentimeters(i), "CM")
        print ("\tcelsiusToFahrenheit(" + str(i) +  ") is", celsiusToFahrenheit(i), "degrees Fahrenheit")
    

        
    notDeriv = sampleTake3constantsNowAndOneVariableLater(1, 2, 3)
    print ("\nsampleTake3constantsNowAndOneVariableLater is ==> lambda intercept, xx=1, yy=2, ss=3: xx + 2*yy + 3*ss + 4*intercept")
    for i in range(5):
        print ("\tsampleTake3constantsNowAndOneVariableLater of", i, "equals", notDeriv(i))
