:- initialization(main, main).

value(X, Y) :- Y is -(X * X) + 12 * X + 5.

climb(X, Best) :-
    value(X, V),
    Left is X - 1,
    Right is X + 1,
    value(Left, VL),
    value(Right, VR),
    format('x = ~w, f(x) = ~w~n', [X, V]),
    (   VR >= VL, VR > V
    ->  climb(Right, Best)
    ;   VL > VR, VL > V
    ->  climb(Left, Best)
    ;   Best = X
    ).

main :-
    writeln('Maximising f(x) = -x^2 + 12x + 5 starting from x = -7'),
    climb(-7, Best),
    value(Best, V),
    format('Optimum found at x = ~w with f(x) = ~w~n', [Best, V]),
    writeln('Starting from x = 20'),
    climb(20, Best2),
    value(Best2, V2),
    format('Optimum found at x = ~w with f(x) = ~w~n', [Best2, V2]).

/*
OUTPUT:

Maximising f(x) = -x^2 + 12x + 5 starting from x = -7
x = -7, f(x) = -128
x = -6, f(x) = -103
x = -5, f(x) = -80
x = -4, f(x) = -59
x = -3, f(x) = -40
x = -2, f(x) = -23
x = -1, f(x) = -8
x = 0, f(x) = 5
x = 1, f(x) = 16
x = 2, f(x) = 25
x = 3, f(x) = 32
x = 4, f(x) = 37
x = 5, f(x) = 40
x = 6, f(x) = 41
Optimum found at x = 6 with f(x) = 41
Starting from x = 20
x = 20, f(x) = -155
x = 19, f(x) = -128
x = 18, f(x) = -103
x = 17, f(x) = -80
x = 16, f(x) = -59
x = 15, f(x) = -40
x = 14, f(x) = -23
x = 13, f(x) = -8
x = 12, f(x) = 5
x = 11, f(x) = 16
x = 10, f(x) = 25
x = 9, f(x) = 32
x = 8, f(x) = 37
x = 7, f(x) = 40
x = 6, f(x) = 41
Optimum found at x = 6 with f(x) = 41
*/
