#---------- TEST 1 DATA ------------

# Test 1 is for testing the computeOneResidual function
# the result is the residual
# 
# the tests are: (x,y,slope,intercept) 


TEST1A = (1, 2.54, 2.54, 0)
RESULT1A = 0

TEST1B = (1, 2.54, 2.54, 2.61)
RESULT1B = -2.61

TEST1C = (2.51, 67.55, -20, 100.1)
RESULT1C = 17.65

TEST1D = (-4.2, 0, 20.5, -88.6)
RESULT1D = 174.7


#---------- TEST 2 DATA ------------

# Test 2 is for testing the computeSumOfSquaredResiduals function
# the result is the RSS
# 
# the tests points are lists of (x,y) pairs
# the test lines are (slope,intercept) pairs 

# Test2A - Points that are perfectly on the line so RSS should be zero
TEST2APOINTS=[(-8.9, 46.569), (-4.96, 33.9216), (-4.15, 31.3215), (-0.66, 20.1186), (1.63, 12.7677), (5.98, -1.1958), (8.72, -9.9912), (11.13, -17.7273)]
TEST2ALINE=(-3.21, 18)
RESULT2A = 0.0

# Test 2B - the same points with one extra bad point added in
TEST2BPOINTS=[(0, 18.75),(-8.9, 46.569), (-4.96, 33.9216), (-4.15, 31.3215), (-0.66, 20.1186), (1.63, 12.7677), (5.98, -1.1958), (8.72, -9.9912), (11.13, -17.7273)]
TEST2BLINE=(-3.21, 18)
RESULT2B = 0.5625

TEST2CPOINTS = [(100.5, 475.62), (101.41, 477.1), (102.79, 482.73), (104.76, 488.53), (105.92, 491.77), (106.26, 492.01), (108.72, 500.73), (109.66, 504.7)]
TEST2CLINE = (3.14, 159)
RESULT2C = 4.93295287


TEST2DPOINTS = [(100.5, 475.62), (101.41, 477.1), (102.79, 482.73), (104.76, 488.53), (105.92, 491.77), (106.26, 492.01), (108.72, 500.73), (109.66, 504.7)]
TEST2DLINE = (2.88, 159)
RESULT2D = 6165.884124

#-------------- TEST 3 DATA ------------------
# Test 3 is for testing the compute_d_by_dIntercept_forOneTrainingPoint function
# The result is the slope of the derivative for the RSS equation based on this one point

# POINTandSLOPE are x, y, slope 

# This first point is on the line so the derivative should be zero
TEST3APOINTandSLOPE =(57.6, 490.496, 8.56)
TEST3AINTERCEPT = -2.56
RESULT3A = 0

TEST3BPOINTandSLOPE=(2, 10, 4.5)
TEST3BINTERCEPT = -1
RESULT3B = -4

TEST3CPOINTandSLOPE=(-5, 20, -3.5)
TEST3CINTERCEPT = 0
RESULT3C = -5

TEST3DPOINTandSLOPE=(-5, 0, 0)
TEST3DINTERCEPT = 2
RESULT3D = 4


#-------------- TEST 4 DATA ------------------
# Test 4 is for testing the compute_d_by_dIntercept_forListOfPoints function
# Since I gave you this function it's not worth any points, but if it doesn't 
# work for one of these examples you'd better tell me!!!
# The result is a function that will give you the slope of the derivative for the RSS equation 
# based on the set of points
# the tests points are lists of (x,y) pairs
# the test lines are (slope,intercept) pairs 


# This first set of points are on the line so the derivative should be zero
TEST4APOINTS =[(1, 2.54)]
TEST4ASLOPE = 2.54
TEST4AINTERCEPT = 0
RESULT4A = 0


TEST4BPOINTS=[(-8.9, 46.569), (-4.96, 33.9216), (-4.15, 31.3215), (-0.66, 20.1186), (1.63, 12.7677), (5.98, -1.1958), (8.72, -9.9912), (11.13, -17.7273)]
TEST4BSLOPE= -3.21
TEST4BINTERCEPT = 18
RESULT4B = 0

# These are noisy data points around the actual line y = 3.14x + 4.8
TEST4CPOINTS=[(48.16, 157.07), (53.86, 173.6), (62.51, 202.05), (74.93, 240.66), (82.21, 263.12), (84.37, 269.07), (99.78, 318.46)]
TEST4CSLOPE = 3.14
TEST4CINTERCEPT = 4.8
RESULT4C = -4.3103999

# Same data as above, different intercept
TEST4DPOINTS=[(48.16, 157.07), (53.86, 173.6), (62.51, 202.05), (74.93, 240.66), (82.21, 263.12), (84.37, 269.07), (99.78, 318.46)]
TEST4DSLOPE = 3.14
TEST4DINTERCEPT = 10.2
RESULT4D = 71.2896000



# -------------- TEST 5 DATA ------------------
# 
# This is for trying out gradient descent
TEST5APOINTS = [(0.8, 13.57), (1.9, 14.99), (2.5, 13.88), (3.04, 13.71), (4.56, 14.74), (5.41, 14.77)]
TEST5ALEARNINGRATE = 0.01
TEST5AFIXEDSLOPE = 0.215
TEST5ASTARTINGINTERCEPT = -25
TEST5A_INTERCEPTS = [-20.365103, -16.28639364, -12.6971294032, -9.5385768748, -6.75905064983, -4.31306757185, -2.160602463, -0.2664331676]


TEST5BPOINTS = [(0.75, -104.5), (1.7, -108.26), (2.21, -112.15), (2.68, -114.88), (3.98, -120.94), (4.71, -124.89), (5.05, -126.89)]
TEST5BLEARNINGRATE = 0.025
TEST5BFIXEDSLOPE = -5.2
TEST5BSTARTINGINTERCEPT = 3.5
TEST5B_INTERCEPTS = [-32.8697, -56.51000500, -71.87620325, -81.8642321125, -88.35645087312, -92.5763930675, -95.3193554938, -97.10228107]


