#!/usr/bin/python3

import PA06Data
import gradientDescent
import math
from optparse import OptionParser    # Note: should start using argparse but keeping for now in case <= Python v.3.2 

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


import random

from optparse import OptionParser    # Note: should start using argparse but keeping for now in case <= Python v.3.2 

def setUpArgs():    
    parser = OptionParser()
    
      
    parser.add_option("--gradepart",
                      action = "store", type="int", dest = "justGradeOnePart",
                      help = "Only grade one part of the code (e.g. --gradepart=3)", default = None)  
    
    return (parser.parse_args())


class Tester():  
    def __init__(self):
        # These are class vars not instance vars!!
        self.maxPoints = 0
        self.totalPoints = 0
        
        
         
    # --------------------- report --------------------------------------
    def report(self, string, success, points):
        print(string.rjust(25) + ": ", end="")       
        if success:
            print ("---> PASS ({}/{})".format(points, points))
            self.maxPoints += points
            self.totalPoints += points
        else: 
            print ("---> FAIL (0/{})".format(points))
            self.maxPoints += points


    # ------------------ finalReport --------------------------------------
    def finalReport(self):
        print ("\n" + "="*47)
        print ("="*47)
        print ("="*13 + "  Test Results " +
                 str(self.totalPoints)+ "/" + str(self.maxPoints) +
                 "  " + "="*13 )
        print ("="*47)
        print ("="*47)
        print ()
        print ("(This is NOT your final grade - see assignment on canvas for rubric!)")
        print ()
        print ("*"*50)
        print ("*"*50)
        print ("*** If you are running grade_program on elvis, ***")
        print ("***   please ignore any messages below this    ***")
        print ("***       point about tests passed or failed!  ***")
        print ("*"*50)
        print ("*"*50)
        print ("\n")



    # ------------------- doTests --------------------------------------
    # Run a bunch of tests in a single category    
    def doTests(self, categoryName, listOfTests):
        print("\n" + "="*10 + " " + categoryName + " " + "="*10)
        myTotal = 0
        myMax = 0
        
        for i in listOfTests:
            funcName, points = i
            name, success = funcName()
            if success:
                score = points
            else:
                score = 0
            
            myTotal += score
            myMax += points
            self.report(name, success, points)
        print ()
        print ("******* {} Total: ({}/{}) *******".format(categoryName, myTotal, myMax).upper().rjust(40))
            


   

def readPointsFromFile():
    pass


# compare two floats to see if they are close enough
def checkAnswerClose(computedAnswer, expectedAnswer, error=1e-5):
    if math.isclose(computedAnswer, expectedAnswer, abs_tol=error):
        result=True
    else:
        print ("Error: Expected value:" + str(expectedAnswer), "but got:"+str(computedAnswer))
        result=False
    
    return result   
    
    


'''
-----------------------------part1 ---------------------------
This tests the computeOneResidual function

'''
def part1a():
    try:
        x = gradientDescent.computeOneResidual(*PA06Data.TEST1A)
        result = checkAnswerClose(x, PA06Data.RESULT1A)         
    except:
        result = False               
    return ("TEST1A", result)
        
def part1b():
    try:
        x = gradientDescent.computeOneResidual(*PA06Data.TEST1B)
        result = checkAnswerClose(x, PA06Data.RESULT1B)        
    except:
        result = False
    return ("TEST1B", result)


def part1c():
    try:
        x = gradientDescent.computeOneResidual(*PA06Data.TEST1C)
        result = checkAnswerClose(x, PA06Data.RESULT1C)        
    except:
        result = False
    return ("TEST1C", result)

def part1d():
    try:
        x = gradientDescent.computeOneResidual(*PA06Data.TEST1D)
        result = checkAnswerClose(x, PA06Data.RESULT1D)        
    except:
        result = False
    
    return ("TEST1D", result)


'''
-----------------------------part2 ---------------------------
This tests the computeSumOfSquaredResiduals function

'''
def part2a():
    try:
        pointsList = PA06Data.TEST2APOINTS
        slope, intercept = PA06Data.TEST2ALINE
        x = gradientDescent.computeSumOfSquaredResiduals(pointsList, slope, intercept)
        result = checkAnswerClose(x, PA06Data.RESULT2A)         
    except:
        result = False               
    return ("TEST2A", result)

def part2b():
    try:
        pointsList = PA06Data.TEST2BPOINTS
        slope, intercept = PA06Data.TEST2BLINE
        x = gradientDescent.computeSumOfSquaredResiduals(pointsList, slope, intercept)
        result = checkAnswerClose(x, PA06Data.RESULT2B)         
    except:
        result = False               
    return ("TEST2B", result)

def part2c():
    try:
        pointsList = PA06Data.TEST2CPOINTS
        slope, intercept = PA06Data.TEST2CLINE
        x = gradientDescent.computeSumOfSquaredResiduals(pointsList, slope, intercept)
        result = checkAnswerClose(x, PA06Data.RESULT2C)         
    except:
        result = False               
    return ("TEST2C", result)

def part2d():
    try:
        pointsList = PA06Data.TEST2DPOINTS
        slope, intercept = PA06Data.TEST2DLINE
        x = gradientDescent.computeSumOfSquaredResiduals(pointsList, slope, intercept)
        result = checkAnswerClose(x, PA06Data.RESULT2D)         
    except:
        result = False               
    return ("TEST2D", result)


def part3a():
    try:
        newFunc = gradientDescent.compute_d_by_dIntercept_forOneTrainingPoint(*PA06Data.TEST3APOINTandSLOPE)
        x = newFunc(PA06Data.TEST3AINTERCEPT)
        result = checkAnswerClose(x, PA06Data.RESULT3A)         
    except:
        result = False               
    return ("TEST3A", result)


def part3b():
    try:
        newFunc = gradientDescent.compute_d_by_dIntercept_forOneTrainingPoint(*PA06Data.TEST3BPOINTandSLOPE)
        x = newFunc(PA06Data.TEST3BINTERCEPT)
        result = checkAnswerClose(x, PA06Data.RESULT3B)         
    except:
        result = False               
    return ("TEST3B", result)


def part3c():
    try:
        newFunc = gradientDescent.compute_d_by_dIntercept_forOneTrainingPoint(*PA06Data.TEST3CPOINTandSLOPE)
        x = newFunc(PA06Data.TEST3CINTERCEPT)
        result = checkAnswerClose(x, PA06Data.RESULT3C)         
    except:
        result = False               
    return ("TEST3C", result)

def part3d():
    try:
        newFunc = gradientDescent.compute_d_by_dIntercept_forOneTrainingPoint(*PA06Data.TEST3DPOINTandSLOPE)
        x = newFunc(PA06Data.TEST3DINTERCEPT)
        result = checkAnswerClose(x, PA06Data.RESULT3D)         
    except:
        result = False               
    return ("TEST3D", result)






def part4a():
    try:
        pointsList = PA06Data.TEST4APOINTS
        slope = PA06Data.TEST4ASLOPE
        d_by_dIntercept = gradientDescent.compute_d_by_dIntercept_forListOfPoints(pointsList, slope)
        x = d_by_dIntercept(PA06Data.TEST4AINTERCEPT)
        result = checkAnswerClose(x, PA06Data.RESULT4A)         
    except:
        result = False               
    return ("TEST4A", result)


def part4b():
    try:
        pointsList = PA06Data.TEST4BPOINTS
        slope = PA06Data.TEST4BSLOPE
        d_by_dIntercept = gradientDescent.compute_d_by_dIntercept_forListOfPoints(pointsList, slope)
        x = d_by_dIntercept(PA06Data.TEST4BINTERCEPT)
        result = checkAnswerClose(x, PA06Data.RESULT4B)         
    except:
        result = False               
    return ("TEST4B", result)

def part4c():
    try:
        pointsList = PA06Data.TEST4CPOINTS
        slope = PA06Data.TEST4CSLOPE
        d_by_dIntercept = gradientDescent.compute_d_by_dIntercept_forListOfPoints(pointsList, slope)       
        x = d_by_dIntercept(PA06Data.TEST4CINTERCEPT)
        result = checkAnswerClose(x, PA06Data.RESULT4C)         
    except:
        result = False               
    return ("TEST4C", result)


def part4d():
    try:
        pointsList = PA06Data.TEST4DPOINTS
        slope = PA06Data.TEST4DSLOPE
        d_by_dIntercept = gradientDescent.compute_d_by_dIntercept_forListOfPoints(pointsList, slope)       
        x = d_by_dIntercept(PA06Data.TEST4DINTERCEPT)
        result = checkAnswerClose(x, PA06Data.RESULT4D)         
    except:
        result = False               
    return ("TEST4D", result)



def part5a():
    print ("Starting Test 5A...")
    try:
        pointsList = PA06Data.TEST5APOINTS
        learningRate = PA06Data.TEST5ALEARNINGRATE
        slope = PA06Data.TEST5AFIXEDSLOPE
        startingIntercept = PA06Data.TEST5ASTARTINGINTERCEPT
        gdInator = gradientDescent.GradientDescentInterceptInator(pointsList, learningRate, slope, startingIntercept )     
        
        result = True
        
        for index, value in enumerate(PA06Data.TEST5A_INTERCEPTS):
            gdInator.nextInterceptViaGradientDescent()
            print ("Checking next intercept ...", end="")
            if checkAnswerClose(gdInator.getIntercept(), value):
                print ("success!!")
            else:
                result = False            
    except:
        result = False               
    return ("TEST5A", result)



def part5b():
    print ("Starting Test 5B...")
    try:
        pointsList = PA06Data.TEST5BPOINTS
        learningRate = PA06Data.TEST5BLEARNINGRATE
        slope = PA06Data.TEST5BFIXEDSLOPE
        startingIntercept = PA06Data.TEST5BSTARTINGINTERCEPT
        gdInator = gradientDescent.GradientDescentInterceptInator(pointsList, learningRate, slope, startingIntercept )     
        
        result = True
        
        for index, value in enumerate(PA06Data.TEST5B_INTERCEPTS):
            gdInator.nextInterceptViaGradientDescent()
            print ("Checking next intercept ...", end="")
            if checkAnswerClose(gdInator.getIntercept(), value):
                print ("success!!")
            else:
                result = False            
    except:
        result = False               
    return ("TEST5B", result)



if __name__ == '__main__':
    (options,args) = setUpArgs() 
    
    allTests = Tester()
    
    doTestArgs=[]
    doTestArgs.append(("Part1: computeOneResidual", [(part1a,1), (part1b,1), (part1c,1), (part1d,1)] ))
    doTestArgs.append(("Part2: computeSumOfSquaredResiduals", [(part2a,1), (part2b, 1), (part2c,1), (part2d,1)]))
    doTestArgs.append(("Part3: compute_d_by_dIntercept_forOneTrainingPoint", [(part3a,1), (part3b, 1), (part3c,1), (part3d,1)]))
    doTestArgs.append(("Part4 (uses part3): (0 points - written by Dr. Kay, depends on part 3) compute_d_by_dIntercept_forListOfPoints", [(part4a,0), (part4b, 0), (part4c,0), (part4d,0)]))
    doTestArgs.append(("Part5: (uses parts 3&4) Gradient Descent", [(part5a,1), (part5b,1)]))
        
    
    
    if isinstance(options.justGradeOnePart, int):
        gradeThis = options.justGradeOnePart - 1
        if gradeThis < 0 or gradeThis >= len(doTestArgs):
            print ("\n\n***** There is no part", options.justGradeOnePart, "Grading all parts*****")
            options.justGradeOnePart = None
    
    if not options.justGradeOnePart:   
        for test in (doTestArgs):
            allTests.doTests(*test)
            
    else:
        allTests.doTests(*doTestArgs[gradeThis])
            
    
    allTests.finalReport()
    

    
