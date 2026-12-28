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

astar(Start, Goal, Path, Cost) :-
    h(Start, H),
    astar_loop([H-0-[Start]], Goal, [], Reversed, Cost),
    reverse(Reversed, Path).

astar_loop([_-C-[Goal|Rest]|_], Goal, _, [Goal|Rest], C) :- !.
astar_loop([_-_-[Node|_]|Open], Goal, Closed, Path, Cost) :-
    memberchk(Node, Closed), !,
    astar_loop(Open, Goal, Closed, Path, Cost).
astar_loop([_-G-[Node|Rest]|Open], Goal, Closed, Path, Cost) :-
    findall(F-G2-[Next, Node|Rest],
            (link(Node, Next, W), \+ memberchk(Next, Closed),
             G2 is G + W, h(Next, H), F is G2 + H),
            Children),
    append(Open, Children, Unsorted),
    keysort(Unsorted, Sorted),
    astar_loop(Sorted, Goal, [Node|Closed], Path, Cost).

main :-
    astar(s, g, Path, Cost),
    format('A* optimal path: ~w~n', [Path]),
    format('Total cost g(n): ~w~n', [Cost]).

/*
OUTPUT:

A* optimal path: [s,a,b,c,g]
Total cost g(n): 7
*/
