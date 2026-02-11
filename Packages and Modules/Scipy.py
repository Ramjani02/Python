#3.)SCIPY

from scipy import integrate
result, error=integrate.quad(lambda x: x**2,0,1)#integrate.quad()-used for integration
print(result)
print(error)

#Example-2
from scipy import optimize
def equation(x):
    return x**3 -2*x -5
root=optimize.fsolve(equation,1)
print(root)