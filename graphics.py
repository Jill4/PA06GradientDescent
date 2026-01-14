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


from matplotlib import pyplot as plt 
from PA06DataStore import DataStore
from gradientDescent import GradientDescentInterceptInator  


from optparse import OptionParser    # Note: should start using argparse but keeping for now in case <= Python v.3.2 
import random



def readArgs():   # DO NOT EDIT THIS FUNCTION!!! 
    parser = OptionParser()
    
    parser.add_option("--setLearningRate",   
                      action = "store", type="float", dest = "learningRate",
                      help = "Set the Learning Rate (default=0.01)", default = 0.01)
    
        
    parser.add_option("--setSlope",
                      action = "store", type="float", dest = "slope",
                      help = "Set the (fixed) value of the slope (default=2.54)", default = 2.54)
    
    parser.add_option("--setMaxNoise",
                      action = "store", type="float", dest = "maxNoise",
                      help = "Set the maximum error you can add/subtract from a y value (default=1)", default = 1)
    
    
    parser.add_option("--setActualTargetIntercept",
                      action = "store", type="float", dest = "actualTargetIntercept",
                      help = "Set the value of the intercept for creating data, i.e. what you hope to compute via gradient descent", default = 0)
    
    
    parser.add_option("--setInitialInterceptGuess",
                      action = "store", type="float", dest = "initialIntercept",
                      help = "Set the Initial guess of the intercept (default=-25.0)", default = -25.0)
    
    
    parser.add_option("--numPoints",
                      action = "store", type="int", dest = "numPoints",
                      help = "Set the number of Training Points (default=28)", default = 28)
    
         
    return (parser.parse_args())

 

 
def generateOneNoisyInchToCMOrOtherPoint(low, high, maxNoise, slope = 2.54, intercept = 0):  
    inch = random.uniform(low, high)
    inch = round(inch, 2)
    perfectCM = inch * slope + intercept
    error = maxNoise
    cm = random.uniform(perfectCM-error, perfectCM+error)
    cm = round(cm, 2)
    return (inch, cm)
        
    

def generateNoisyInchToCMOrOtherData(numPoints, maxNoise=1, slope = 2.54, intercept = 0,  minInch=0.5, maxInch=5.5):
    random.seed(8562564805)  # use the same seed every time so I can duplicate results    
    # ensure that the points spread out a little by dividing the space into 
    # regular intervals 
    intervalLength = (maxInch-minInch)/numPoints
    
    dataStore = DataStore()   
    for i in range(numPoints):
        low = minInch+(i*intervalLength)
        high = minInch + ((i+1)*intervalLength)
        x,y = generateOneNoisyInchToCMOrOtherPoint(low, high, maxNoise, slope, intercept)
        dataStore.addPoint(x,y)
        
    
    return dataStore  
         
               

class GradientDescentGraphics():    
    def __init__(self, dataStore, options): 
        
        # store arguments
        self.dataStore = dataStore
        self.options = options # probably don't need this...
        
        
        self.slope = options.slope
        self.intercept = options.initialIntercept
        
        print ("\nRunning Gradient Descent")
        print ("Pointslist =", dataStore.getPointList())
        print ("LearningRate =", options.learningRate)
        print ("Fixed slope =",  self.slope)
        print ("Starting intercept = ", self.intercept)
        self.gdInator = GradientDescentInterceptInator(dataStore.getPointList(), options.learningRate, self.slope, self.intercept )     
                       
        # set up initial graph
        self.fig = plt.figure("*** Click on the graph to do gradient descent ***")
        self.ax = self.fig.add_subplot(111) # a 1x1 subplot - in location 1 
        
        lineStuff = "Current (Correct) Slope: " + str(round(self.slope,3)) + "  Current Intercept Guess: " + str(round(self.intercept,3))
        self.ax.set_title("*** Click on the graph to do gradient descent ***\n" + lineStuff, color='fuchsia')
        minX, maxX = self.dataStore.getXBounds()
        minY = minX*self.slope + self.intercept
        maxY = maxX*self.slope + self.intercept
        xVals = [minX, maxX]
        yVals = [minY, maxY]
        
        self.line, = self.ax.plot(xVals,yVals, color ='green')
        
        xPoints, yPoints = self.dataStore.getPointsFormattedForGraphics()
        self.ax.scatter(xPoints, yPoints, s=20)
           
        # set up event handling           
        self.cid = self.line.figure.canvas.mpl_connect('button_press_event', self)
                   
    
    def makeTitle(self):
        title = "Current (Correct) Slope: " + str(round(self.slope,6)) + "\nCurrent Intercept Guess: " + str(self.intercept)
        return title
                 
    
    # This function gets called every time you click the window
    def __call__(self, event):
           
        # if you don't click inside the graph then return
        if event.inaxes!=self.line.axes: return
        
        self.gdInator.nextInterceptViaGradientDescent()
        self.slope = self.gdInator.getSlope()
        self.intercept = self.gdInator.getIntercept()
        self.ax.set_title(self.makeTitle(), color = 'fuchsia')
        
        
        minX, maxX = self.dataStore.getXBounds()
        minY = minX*self.slope + self.intercept
        maxY = maxX*self.slope + self.intercept
        xVals = [minX, maxX]
        yVals = [minY, maxY]
        
        self.line.set_data(xVals, yVals)
                
        plt.show()
        
        


        
if __name__ == "__main__": 
    # You can use the -h option to see all possible arguments
    (options,args) = readArgs()   
    
    # Fill the dataStore with some noisy data

    dataStore = generateNoisyInchToCMOrOtherData(options.numPoints, options.maxNoise, options.slope, options.actualTargetIntercept)

    
    # Start the gradient descent demo
    graphics = GradientDescentGraphics(dataStore, options)
    plt.show()
    
