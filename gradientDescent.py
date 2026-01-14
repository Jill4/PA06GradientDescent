#!/usr/bin/python3


'''
********************************************************************
README README README README README README README README README README
********************************************************************
README README README README README README README README README README
********************************************************************
README README README README README README README README README README
********************************************************************
                
       
    Permission to view and or use this code may ONLY be granted by 
    Dr. Jennifer Kay (kay@rowan.edu)
    
    If you have obtained a copy of this code from a source other than
    Dr. Kay, you must delete it IMMEDIATELY. Otherwise this will be 
    considered to be cheating - EVEN IF THE ASSIGNMENT HAS ALREADY
    BEEN COMPLETED. 

********************************************************************
README README README README README README README README README README
********************************************************************
README README README README README README README README README README
********************************************************************
README README README README README README README README README README
********************************************************************
'''


  


    

    

'''
---------------------------------------------------------
---------------------------------------------------------
--------------- computeOneResidual ----------------------
---------------------------------------------------------
---------------------------------------------------------

given 
    - a single data point defined by (xVal, yVal) 
    - a 2D line defined by slope & intercept 
compute one residual 

Note: Here we're looking for the actual residual, 
     **NOT** the square of the residual! 
     
All 4 parameters below are floats

'''       
def computeOneResidual(xVal, yVal, slope, intercept):
    # Calculate the predicted y value using the line equation: y = slope * x + intercept
    predictedY = slope * xVal + intercept
    
    # Calculate the residual: actual y - predicted y
    residual = yVal - predictedY
    
    return residual


'''

--------------------------------------------------------
--------------------------------------------------------
----------- computeSumOfSquaredResiduals ---------------
--------------------------------------------------------
--------------------------------------------------------

Given a List of (x,y) tuples along with slope and intercept
compute the residual sum of squares 

**Make sure you use the equation that we defined in lecture** 
   
Here's an example of an x_y_pairList with 3 points:
    [(-8.9, 46.569), (-4.96, 33.9216), (-4.15, 31.3215)]

slope and intercept are both floats

(feel free to call your computeOneResidual function)

'''
   
def computeSumOfSquaredResiduals(x_y_pairList, slope, intercept):
    # Initialize the sum of squared residuals
    sumSquaredResiduals = 0
    
    # Loop through each (x, y) pair in the list
    for x, y in x_y_pairList:
        # Compute the residual for this point
        residual = computeOneResidual(x, y, slope, intercept)
        
        # Square the residual and add to the sum
        sumSquaredResiduals += residual ** 2
    
    return sumSquaredResiduals

'''
-------------------------------------------------------------------------------
-------------------------------------------------------------------------------
---------------- compute_d_by_dIntercept_forOneTrainingPoint ------------------
-------------------------------------------------------------------------------
-------------------------------------------------------------------------------

 Figure out the contribution to the derivative from a single point
 i.e do this on paper first:
 
 **** There are much more detailed instructions in the assignment - go look at it!!! ***
 
      1)  Write down the generic equation for the square of the residual
          at a single point (x,y) given the slope and intercept 
          
          This should be an equation that has 4 variables: x, y, slope, intercept      
                
      2)  Write down the generic equation for the derivative of
          that equation. Remember when you're figuring out the derivative,
          you can assume that x,y,and slope are constants.
          
          Now you should have another mathematical equation that is a function of 
          x, y, slope, and intercept. 
          
      3) Pause and take a minute to look at examples of python lambda functions in lambdaDemo.py 
         
      4) Last step - now you have to actually write a tiny bit of code.
         You need to fix the lambda function below.
         
         Right now the lambda function returns the sum of its argument (the intercept) and the slope 
         given as an argument to compute_d_by_dIntercept_forOneTrainingPoint
         
         You should delete the 
                intercept + ss
         after the colon, and replace it with the equation that you computed in 
         part 2 above. 
     
      

'''

def compute_d_by_dIntercept_forOneTrainingPoint(xVal, yVal, slope):
    # you need to fix the code after the colon on the next line
    myLambdaFunction = lambda intercept, xx=xVal, yy=yVal, ss=slope: 2 * (ss * xx + intercept - yy)
    return (myLambdaFunction)
    
    

'''-------------------------------------------------------------------------------
-------------------------------------------------------------------------------
---------------------- compute_d_by_dIntercept_forListOfPoints -----------
-------------------------------------------------------------------------------
-------------------------------------------------------------------------------
 
    I've implemented this for you. It returns a function that takes the intercept
    as an argument and figures out d_by_dIntercept at that intercept value. 
    
    Example of usage:
    points = [(-8.9, 46.569), (-4.96, 33.9216), (-4.15, 31.3215)]
    slope = -3
    derivative = compute_d_by_dIntercept_forListOfPoints(points,slope)
    
    # now lets compute the derivative when intercept == 5
    foo = derivative(5)
    
'''
# DO NOT CHANGE THIS FUNCTION!!!!
# DO NOT CHANGE THIS FUNCTION!!!!
# DO NOT CHANGE THIS FUNCTION!!!!
def compute_d_by_dIntercept_forListOfPoints(listOfXYPoints, slope):
    allFuncs=[]
    for point in listOfXYPoints:
        x,y = point
        f = compute_d_by_dIntercept_forOneTrainingPoint(x,y,slope)
        allFuncs.append(f)  
    return (lambda intercept, funcs=allFuncs:sum([f(intercept) for f in funcs]))



# ---------------------- GradientDescentInterceptInator --------------------
'''     
    IMPORTANT:
    The goal is to find the y-intercept of the best-fit line for a set of points
    
    We're going to assume that the slope of the line is already known (and given to 
    you when you initialize the object) and your job is to figure out the y-intercept 
    of the best-fit line using gradient descent.
       
    Remember  there are two slopes that you will need to think about in this problem:
        1) The slope of the best-fit line (given to you)
        2) The slope of the Residual Sum of squares (RSS) curve (i.e. the derivative
            of RSS with respect to the y-intercept of the best-fit line.)
    Please be sure that your variable names distinguish what slope you're 
    talking about!!   
    
    You only need to edit one function in here: nextInterceptViaGradientDescent 
    
'''
   

   
class GradientDescentInterceptInator():
    
    '''
    ------ init -------
    
    Initialize with: 
        -- listOfPoints: A list of (x,y) points - your training data that you want to fit the line to
             e.g. [(-8.9, 46.569), (-4.96, 33.9216), (-4.15, 31.3215), (-0.66, 20.1186)]
        
        -- learningRate: a float - the learning rate that you'll use for this class
        
        -- knownSlopeOfBestFitLine: a float
          (This will never change - for this assignment we know the slope)
           
        -- firstGuessAtIntercept: a float
           (this is your first guess that you will improve through gradient descent)
           
    ''' 
    # Do not change __init__ code
    def __init__(self, listOfPoints, learningRate, knownSlopeOfBestFitLine, firstGuessAtIntercept):       
        self.derivative = compute_d_by_dIntercept_forListOfPoints(listOfPoints, knownSlopeOfBestFitLine) 
        self.knownSlopeOfBestFitLine = knownSlopeOfBestFitLine   # remember, this never changes!
        self.currentInterceptGuess = firstGuessAtIntercept 
        self.learningRate = learningRate           
    
    def getLearningRate(self):   # don't change 
        return self.learningRate
    
    def getSlope(self): # don't change 
        return self.knownSlopeOfBestFitLine
    
    def getIntercept(self): # don't change
        return self.currentInterceptGuess
     
    
    ''' --------------------- nextInterceptViaGradientDescent --------------------------------
    Update the value of self.currentInterceptGuess by doing one round of gradient descent
    using the  data in self.dataStore
    
    I compute the value of the derivative for you. You just need to figure out the step size
    and the updated self.self.currentInterceptGuess 

    '''
    def nextInterceptViaGradientDescent(self):
        currentDerivative = self.derivative(self.currentInterceptGuess) # do not change
        
        # You fill in code here that figures out the next guess of the 
        # intercept and assigns it to self.currentInterceptGuess 
        self.currentInterceptGuess = self.currentInterceptGuess - self.learningRate * currentDerivative
        
        return self.currentInterceptGuess  # do not change!!!
          
    
        
    



if __name__ == "__main__": 
    

    print ("\n\nShouldn't you be running the rowanPA06Tester.py code? ")
