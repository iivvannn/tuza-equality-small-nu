# Reproducción: igualdad en Tuza para ν ≤ 4

Requisitos: g++ (C++17), Python 3 con networkx y python-sat, nauty (`nauty-geng`).

```sh
g++ -O2 -march=native -o tz8 tz8.cpp
# k <= 3 (segundos)
for f in s_a b_a p_a w_a c_a; do ./tz8 eq_$f.txt < $f.in | tail -1; done
# k = 4: 10 formas en 50 trozos reanudables cada una (~1 hora de CPU)
mkdir -p jobs3 && cp s4a_*.in . && ./jobrun3.sh && ./summary3.sh
# verificación independiente de los casos de igualdad (MaxSAT + búsqueda de K4/K5)
python3 -I eqcheck_c.py s4a_6.in eq_s4a_6.txt
python3 -I crosscheck.py s4a_6.in eq_s4a_6.txt
# control negativo: con la cota 2k-1 deben salir contraejemplos
sed '1s/ 6$/ 5/' w_a.in | ./tz8 /dev/null | tail -1
# fuerza bruta: todos los grafos conexos hasta 9 vértices
for n in 4 5 6 7 8 9; do nauty-geng -cq $n | python3 -I strong.py | tail -1; done
```

Formato de entrada de `tz8`: `k nS cota`, k líneas con los triángulos del empaquetamiento y, después, el número de automorfismos seguido de las permutaciones (lo genera `aut.py`).
`equality_cases_all.txt` contiene los 97 casos de igualdad que salen de la búsqueda.

Nota: algunos scripts tienen rutas fijas (/tmp/tz, /tmp/tuza). Copia la carpeta a /tmp/tz antes de ejecutar, o edita las rutas.
