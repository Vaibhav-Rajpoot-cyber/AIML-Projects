:- initialization(main, main).

edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(d, g).
edge(e, g).
edge(f, g).
edge(g, h).

connected(X, Y) :- edge(X, Y).
connected(X, Y) :- edge(Y, X).

bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, [Start], Reversed),
    reverse(Reversed, Path).

bfs_queue([[Goal|Rest]|_], Goal, _, [Goal|Rest]) :- !.
bfs_queue([[Node|Rest]|Queue], Goal, Visited, Path) :-
    findall([Next, Node|Rest],
            (connected(Node, Next), \+ memberchk(Next, Visited)),
            Extended),
    findall(Next, member([Next|_], Extended), NewNodes),
    append(Visited, NewNodes, Visited2),
    append(Queue, Extended, Queue2),
    bfs_queue(Queue2, Goal, Visited2, Path).

main :-
    bfs(a, h, P1),
    length(P1, L1), E1 is L1 - 1,
    format('Shortest path a to h: ~w (edges: ~w)~n', [P1, E1]),
    bfs(c, e, P2),
    length(P2, L2), E2 is L2 - 1,
    format('Shortest path c to e: ~w (edges: ~w)~n', [P2, E2]),
    ( bfs(a, z, _) -> true ; writeln('No path from a to z') ).

/*
OUTPUT:

Shortest path a to h: [a,b,d,g,h] (edges: 4)
Shortest path c to e: [c,f,g,e] (edges: 3)
No path from a to z
*/
