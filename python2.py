print("Ikume's Intergral Calculator")
import sympy as sp
x = sp.symbols('x')
while True:
    poly = input("f(x)=")
    if poly=='z':
        break

    else:
        poly = sp.sympify(poly)  
        results=sp.integrate(poly,x)
        print("intergral=")
        sp.pprint(results)
