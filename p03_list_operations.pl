:- initialization(main, main).

my_append([], L, L).
my_append([H|T], L, [H|R]) :- my_append(T, L, R).

my_reverse(L, R) :- my_reverse(L, [], R).
my_reverse([], Acc, Acc).
my_reverse([H|T], Acc, R) :- my_reverse(T, [H|Acc], R).

my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).

my_length([], 0).
my_length([_|T], N) :- my_length(T, N1), N is N1 + 1.

main :-
    my_append([1, 2, 3], [4, 5], A),
    format('append([1,2,3],[4,5]) = ~w~n', [A]),
    my_reverse([a, b, c, d], R),
    format('reverse([a,b,c,d]) = ~w~n', [R]),
    ( my_member(c, [a, b, c, d]) -> writeln('c is a member') ; writeln('c is not a member') ),
    ( my_member(z, [a, b, c, d]) -> writeln('z is a member') ; writeln('z is not a member') ),
    my_length([10, 20, 30, 40, 50], N),
    format('length = ~w~n', [N]),
    findall(X-Y, my_append(X, Y, [1, 2]), Splits),
    format('all splits of [1,2]: ~w~n', [Splits]).

/*
OUTPUT:

append([1,2,3],[4,5]) = [1,2,3,4,5]
reverse([a,b,c,d]) = [d,c,b,a]
c is a member
z is not a member
length = 5
all splits of [1,2]: [[]-[1,2],[1]-[2],[1,2]-[]]
*/
