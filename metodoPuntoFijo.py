def punto_fijo(g, x0, tol=1e-6, max_iter=30): x = x0; [print(f"Iter {i+1}: x = {(x:=g(x)):.8f}") for i in range(max_iter)]; return x

import math
g_ej = lambda x: math.cos(x)
resultado = punto_fijo(g_ej, 0.5)
print(f"--- RESULTADO FINAL: {resultado:.8f} ---")
