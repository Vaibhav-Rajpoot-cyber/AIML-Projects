:- initialization(main, main).

queens(N, Queens) :-
    numlist(1, N, Columns),
    place(Columns, Columns, [], Queens).

place([], _, Queens, Queens).
place([_|Rows], Columns, Placed, Queens) :-
    select(Q, Columns, Remaining),
    safe(Q, Placed, 1),
    place(Rows, Remaining, [Q|Placed], Queens).

safe(_, [], _).
safe(Q, [Q1|Rest], Distance) :-
    Q =\= Q1 + Distance,
    Q =\= Q1 - Distance,
    D1 is Distance + 1,
    safe(Q, Rest, D1).

print_board(Queens) :-
    length(Queens, N),
    forall(member(Q, Queens),
           ( forall(between(1, N, C),
                    ( C =:= Q -> write('Q ') ; write('. ') )),
             nl )).

main :-
    N = 8,
    queens(N, Solution),
    format('First solution for ~w queens: ~w~n', [N, Solution]),
    print_board(Solution),
    forall(member(K, [4, 5, 6, 7, 8]),
           ( findall(S, queens(K, S), All),
             length(All, Count),
             format('Solutions for ~w queens: ~w~n', [K, Count]) )).

/*
OUTPUT:

First solution for 8 queens: [4,2,7,3,6,8,5,1]
. . . Q . . . . 
. Q . . . . . . 
. . . . . . Q . 
. . Q . . . . . 
. . . . . Q . . 
. . . . . . . Q 
. . . . Q . . . 
Q . . . . . . . 
Solutions for 4 queens: 2
Solutions for 5 queens: 10
Solutions for 6 queens: 4
Solutions for 7 queens: 40
Solutions for 8 queens: 92
*/
