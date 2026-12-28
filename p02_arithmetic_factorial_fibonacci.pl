:- initialization(main, main).

add(X, Y, Z) :- Z is X + Y.
subtract(X, Y, Z) :- Z is X - Y.
multiply(X, Y, Z) :- Z is X * Y.
divide(X, Y, Z) :- Y =\= 0, Z is X / Y.
modulo(X, Y, Z) :- Y =\= 0, Z is X mod Y.
power(X, Y, Z) :- Z is X ** Y.

factorial(0, 1) :- !.
factorial(N, F) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, F1),
    F is N * F1.

fibonacci(0, 0).
fibonacci(1, 1).
fibonacci(N, F) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fibonacci(N1, F1),
    fibonacci(N2, F2),
    F is F1 + F2.

fibonacci_series(N, Series) :-
    findall(F, (between(0, N, I), fibonacci(I, F)), Series).

main :-
    add(12, 8, A), format('12 + 8 = ~w~n', [A]),
    subtract(12, 8, B), format('12 - 8 = ~w~n', [B]),
    multiply(12, 8, C), format('12 * 8 = ~w~n', [C]),
    divide(12, 8, D), format('12 / 8 = ~w~n', [D]),
    modulo(12, 8, E), format('12 mod 8 = ~w~n', [E]),
    power(2, 10, P), format('2 ^ 10 = ~w~n', [P]),
    factorial(6, F6), format('Factorial of 6 = ~w~n', [F6]),
    factorial(10, F10), format('Factorial of 10 = ~w~n', [F10]),
    fibonacci_series(12, S), format('Fibonacci series up to term 12: ~w~n', [S]).

/*
OUTPUT:

12 + 8 = 20
12 - 8 = 4
12 * 8 = 96
12 / 8 = 1.5
12 mod 8 = 4
2 ^ 10 = 1024
Factorial of 6 = 720
Factorial of 10 = 3628800
Fibonacci series up to term 12: [0,1,1,2,3,5,8,13,21,34,55,89,144]
*/
