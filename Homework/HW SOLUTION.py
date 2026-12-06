"""Import your modules here:"""

#import packages in the line below:
import sympy as sp
import numpy as np

#import sympy symbols
from sympy import *
x,y,t= symbols('x y t')


###########################################################################################

def theProblem():
    #try to write y= sin(x) in python on the line below
    y = sp.sin(x)
    
    #print y and see how python formats the equation:
    print("y =",y)
    
    #f is given to us as a vector that we code as a vector where f=[x conpoment, y conponment]
    f =[sp.exp(x), y**2]
    
    #print F in the line below
    print("F =",f)
    
    #write y as the variable s in the line below
    s=[x,y]
    
    #print y_v
    print("s =", s)
        
    #write the return statement returning y_v and f
    return s, f


def Finding_ds(s):
    #take the derivative of the x and y conponment of y_v
    ds_x = sp.diff(s[0], x)
    ds_y= sp.diff(s[1], x)
    
    #make a new list called ds, which contains the x and y conponent of ds
    ds = [ds_x,ds_y]
    
    #return ds
    return ds

def Solve(f,ds):
    #write a statment that will date the dot product of f and ds
    expr =np.dot(f,ds)
    
    #write an expression that will intergrate the expression from 0 to 2pi
    ans = integrate(expr, (x, 0, 2*np.pi))
    
    #return the answer to the main terminal
    return ans
    
    
def main():
    #make theProblem return two variables y_v and f
    s, f = theProblem()
    
    #make Finding_ds() return the variable ds with the parameter y_v
    ds = Finding_ds(s)
    print("ds =",ds)
    
    #write a statement that will call the Solve function with two parameter, f and ds
    print("Work =",Solve(f, ds), "units")

if __name__ == "__main__":
    main()