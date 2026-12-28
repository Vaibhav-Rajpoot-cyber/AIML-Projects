:- initialization(main, main).

landscape([1, 3, 5, 7, 9, 8, 6, 4, 3, 2, 3, 5, 8, 12, 16, 20, 17, 12, 7, 3]).

value(X, V) :- landscape(L), nth0(X, L, V).

in_range(X) :- landscape(L), length(L, N), X >= 0, X < N.

hill_climb(X, Best) :-
    value(X, V),
    Left is X - 1,
    Right is X + 1,
    ( in_range(Left) -> value(Left, VL) ; VL = -1 ),
    ( in_range(Right) -> value(Right, VR) ; VR = -1 ),
    (   VR >= VL, VR > V -> hill_climb(Right, Best)
    ;   VL > VR, VL > V -> hill_climb(Left, Best)
    ;   Best = X
    ).

anneal(Start, Best) :-
    value(Start, V),
    anneal_loop(Start, V, Start, V, 10.0, Best).

anneal_loop(_, _, Best, _, T, Best) :- T < 0.01, !.
anneal_loop(Cur, CurV, Best, BestV, T, Result) :-
    random_between(1, 3, Step),
    random_between(0, 1, Dir),
    ( Dir =:= 0 -> Cand is Cur + Step ; Cand is Cur - Step ),
    (   in_range(Cand)
    ->  value(Cand, CandV),
        Delta is CandV - CurV,
        random(R),
        (   ( Delta > 0 ; R < exp(Delta / T) )
        ->  Next = Cand, NextV = CandV
        ;   Next = Cur, NextV = CurV
        )
    ;   Next = Cur, NextV = CurV
    ),
    (   NextV > BestV
    ->  NewBest = Next, NewBestV = NextV
    ;   NewBest = Best, NewBestV = BestV
    ),
    T2 is T * 0.97,
    anneal_loop(Next, NextV, NewBest, NewBestV, T2, Result).

count_global(Runs, Count) :-
    findall(1, (between(1, Runs, _), anneal(0, B), value(B, 20)), Hits),
    length(Hits, Count).

main :-
    set_random(seed(7)),
    hill_climb(0, HC),
    value(HC, HV),
    format('Hill climbing from index 0 stops at index ~w with value ~w~n', [HC, HV]),
    anneal(0, SA),
    value(SA, SV),
    format('Simulated annealing from index 0 reaches index ~w with value ~w~n', [SA, SV]),
    Runs = 50,
    count_global(Runs, Hits),
    format('Simulated annealing found the global maximum (20) in ~w of ~w runs~n', [Hits, Runs]),
    ( value(HC, 20) -> HillHits = 1 ; HillHits = 0 ),
    format('Hill climbing found the global maximum in ~w of 1 deterministic run from index 0~n', [HillHits]).

/*
OUTPUT:

Hill climbing from index 0 stops at index 4 with value 9
Simulated annealing from index 0 reaches index 15 with value 20
Simulated annealing found the global maximum (20) in 29 of 50 runs
Hill climbing found the global maximum in 0 of 1 deterministic run from index 0
*/
