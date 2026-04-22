#Definición de la función
def newton_raphson(f, df, x0, tol=1e-6, max_iter=50):
    x = x0
    for i in range(max_iter):
        dfx = df(x)
        if abs(dfx) < 1e-12: break
        x_nuevo = x - f(x) / dfx
        print("Iteracion {0}: x = {1:.8f}".format(i+1, x_nuevo))
        if abs(x_nuevo - x) < tol: return x_nuevo
        x = x_nuevo
    return x

#Ejecución
import math
f = lambda x: x**2 - 2
df = lambda x: 2*x
resultado = newton_raphson(f, df, 1.5)
print("Resultado final: {0:.8f}".format(resultado))