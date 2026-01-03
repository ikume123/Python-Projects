import sympy as sp
x = sp.symbols('x')
print("Ikume's Derivate Calculator")
print("in python:type your equation")
print("type 'z' to end")
while True:
    poly_str = input("f(x)=")
    if poly_str== 'z':
        break
    poly=sp.sympify(poly_str)
    derivative=sp.diff(poly,x)
    print("f'(x)=",derivative)