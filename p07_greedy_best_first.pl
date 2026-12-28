:- initialization(main, main).

edge(s, a, 1).
edge(s, b, 4).
edge(a, b, 2).
edge(a, c, 5).
edge(b, c, 1).
edge(b, d, 6).
edge(c, g, 3).
edge(d, g, 2).

link(X, Y, W) :- edge(X, Y, W).
link(X, Y, W) :- edge(Y, X, W).

h(s, 6).
h(a, 5).
h(b, 3).
h(c, 3).
h(d, 2).
h(g, 0).

greedy(Start, Goal, Path, Cost) :-
    h(Start, H),
    greedy_loop([H-[Start]], Goal, [], Reversed),
    reverse(Reversed, Path),
    path_cost(Path, Cost).

greedy_loop([_-[Goal|Rest]|_], Goal, _, [Goal|Rest]) :- !.
greedy_loop([_-[Node|_]|Open], Goal, Closed, Path) :-
    memberchk(Node, Closed), !,
    greedy_loop(Open, Goal, Closed, Path).
greedy_loop([_-[Node|Rest]|Open], Goal, Closed, Path) :-
    findall(H-[Next, Node|Rest],
            (link(Node, Next, _), \+ memberchk(Next, Closed), \+ memberchk(Next, [Node|Rest]), h(Next, H)),
            Children),
    append(Children, Open, Unsorted),
    keysort(Unsorted, Sorted),
    greedy_loop(Sorted, Goal, [Node|Closed], Path).

path_cost([_], 0).
path_cost([X, Y|T], Cost) :-
    link(X, Y, W),
    path_cost([Y|T], C1),
    Cost is W + C1.

main :-
    greedy(s, g, Path, Cost),
    format('Greedy Best-First path: ~w~n', [Path]),
    format('Path cost: ~w~n', [Cost]).

/*
OUTPUT:

Greedy Best-First path: [s,b,d,g]
Path cost: 12
*/
