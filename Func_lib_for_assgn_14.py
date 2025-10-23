# Name:Roshan Yadav
# Roll No: 2311144
# Purpose: This is a Function lib for Assignment-14: Runge Kutta 4

import matplotlib.pyplot as plt
import math


def f(y=None,x=None,t=None):
    """Returns Functions"""

    # For question 1: dy/dx=f(x) where f(x)=()
    if t==1:
        return (x + y)**2
    
    

def rk4(t=1,a=0,b=2,h=0.1,y0=1):
    N=int((b-a)/h)
    x=a
    Y=[]
    X=[]
    Y.append(y0)
    X.append(a)
    for i in range(0,N):
        y_n=Y[i]
        x=X[i]
        k_1= h*f(y=y_n,x=x,t=t)
        k_2=h*f(y=y_n + k_1/2, x= x + h/2, t=t)
        k_3= h*f(y=y_n + k_2/2,x=x+h/2,t=t)
        k_4=h*f(y=y_n + k_3,x=x+h,t=t)
        y_new= y_n + (k_1 + 2*k_2 +2*k_3 + k_4)/6
        Y.append(y_new)
        X.append(x+h)
    
    return X,Y

def SHO(a=0,b=40,h=0.01,x0=1,v0=0):
    u=0.15
    k=1.0
    m=1.0
    w=1.0
    w2=w**2
    N=int((b-a)/h)
    V=[]
    X=[]
    T=[]
    E=[]
    V.append(v0)
    X.append(x0)
    T.append(a)
    dt=h
    e=(1/2)*m*(v0**2) + (1/2)*k*(x0**2)
    E.append(e)
    
    for i in range(0,N):
        v=V[i]
        x=X[i]
        t=T[i]

        k_1x=dt*v
        k_1v=dt*(-u*(v) - (w2)* (x))

        k_2x=dt*(v + (k_1v)/2)
        k_2v=dt*(-u*(v +(k_1v)/2) - (w2)* (x + (k_1x)/2))

        k_3x=dt*(v + (k_2v)/2)
        k_3v=dt*(-u*(v +(k_2v)/2) - (w2)* (x + (k_2x)/2))

        k_4x=dt*(v+k_3v)
        k_4v=dt*((-u*(v +k_3v) - (w2)* (x + k_3x)))

        x= x+ (k_1x + 2*k_2x + 2*k_3x + k_4x)/6
        v= v+ (k_1v + 2*k_2v + 2*k_3v + k_4v)/6
        t=t+dt

        X.append(x)
        V.append(v)
        T.append(t)
        e=(1/2)*m*(v**2) + (1/2)*k*(x**2)
        E.append(e)

    return X,V,E,T
 