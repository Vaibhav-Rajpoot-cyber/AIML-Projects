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
