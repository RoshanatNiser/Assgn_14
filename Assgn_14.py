# Name:Roshan Yadav
# Roll No: 2311144
# Assignment-14: Runge kutta 4

from Func_lib_for_assgn_14 import *

def h(x):
    """Analytical solution for the differential equations"""
    return math.tan(x + (math.pi)/4) - x

# For Question_1
a = 0
b = (math.pi) / 5
N = int((b - a) / 0.1)
X_4 = []
Y_4= []
x = a
for i in range(0, N + 1):
    X_4.append(x)
    Y_4.append(h(x=x))
    x = x + 0.1

X_1,Y_1=rk4(t=1,a=0,b=(math.pi)/5,y0=1,h=0.1)
X_2,Y_2=rk4(t=1,a=0,b=(math.pi)/5,y0=1,h=0.25)
X_3,Y_3=rk4(t=1,a=0,b=(math.pi)/5,y0=1,h=0.45)

plt.plot(X_1, Y_1, label='For h=0.1', marker='o', markersize=4)
plt.plot(X_2, Y_2, label='For h=0.25', marker='s', markersize=4)
plt.plot(X_3,Y_3, label='For h=0.45', marker='^', markersize=4)
plt.plot(X_4,Y_4, label='Analytical value', linewidth=2)
plt.title('For Question 1: dy/dx = (x +y)^2, y(0) = 1')
plt.xlabel('x')
plt.ylabel('y(x)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig(f"Assgn_14_Question_1.png", dpi=300, bbox_inches='tight')
plt.close()

# Question 2:

X,V,E,T=SHO(a=0,b=40,x0=1,v0=0)
plt.plot(T, V, linewidth=2)
plt.title('For Question 2: V vs T, v(t)=0')
plt.xlabel('t')
plt.ylabel('V(t)')
plt.grid(True, alpha=0.3)
plt.savefig(f"Assgn_14_Question_2_V_vs_T.png", dpi=300, bbox_inches='tight')
plt.close()

plt.plot(T, X, linewidth=2)
plt.title('For Question 2: X vs T, x(0) = 1.0')
plt.xlabel('t')
plt.ylabel('x(t)')
plt.grid(True, alpha=0.3)
plt.savefig(f"Assgn_14_Question_2_X_vs_T.png", dpi=300, bbox_inches='tight')
plt.close()

plt.plot(T, E, linewidth=2)
plt.title('For Question 2: E vs T')
plt.xlabel('t')
plt.ylabel('E(t)')
plt.grid(True, alpha=0.3)
plt.savefig(f"Assgn_14_Question_2_E_vs_T.png", dpi=300, bbox_inches='tight')
plt.close()





