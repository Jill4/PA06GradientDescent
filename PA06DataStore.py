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

# This class stores a List of (x,y) points
# some of the functions make it easier for the 
# graphics module to work later. 

class DataStore():    # ****** DO NOT EDIT THIS CLASS *******
    def __init__(self):
        self.pointData = []        
        
    def addPoint(self,x,y):
        point = (x,y)  # make a tuple
        self.pointData.append(point)       
    
    # pointList should be a list of (x,y) tuples
    def addPointList(self, pointList):    
        for onePoint in pointList:
            self.addPoint(onePoint)
        
    def getPointList(self):
        return self.pointData
       
    def getPointsFormattedForGraphics(self):
        xList = []
        yList = []
        for point in (self.pointData):
            xList.append(point[0])
            yList.append(point[1])
        bothLists = (xList, yList)
        return bothLists    
    
    def getXBounds(self):
        allX, allY = self.getPointsFormattedForGraphics()      
        allX.sort()
        low = allX[0]
        high = allX[-1]
        return (low,high)
    
    