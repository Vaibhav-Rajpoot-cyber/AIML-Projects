:- initialization(main, main).

color(red).
color(green).
color(blue).

region(wa).
region(nt).
region(sa).
region(q).
region(nsw).
region(v).
region(t).

adjacent(wa, nt).
adjacent(wa, sa).
adjacent(nt, sa).
adjacent(nt, q).
adjacent(sa, q).
adjacent(sa, nsw).
adjacent(sa, v).
adjacent(q, nsw).
adjacent(nsw, v).

neighbours(A, B) :- adjacent(A, B).
neighbours(A, B) :- adjacent(B, A).

conflict(Region, Color, Assigned) :-
    member(Other-Color, Assigned),
    neighbours(Region, Other).

assign([], Assigned, Assigned).
assign([Region|Rest], Assigned, Solution) :-
    color(Color),
    \+ conflict(Region, Color, Assigned),
    assign(Rest, [Region-Color|Assigned], Solution).

solve(Solution) :-
    findall(R, region(R), Regions),
    assign(Regions, [], Reversed),
    reverse(Reversed, Solution).

main :-
    solve(Solution),
    writeln('First valid colouring:'),
    forall(member(R-C, Solution), format('  ~w -> ~w~n', [R, C])),
    findall(S, solve(S), All),
    length(All, N),
    format('Total valid colourings with 3 colours: ~w~n', [N]).

/*
OUTPUT:

First valid colouring:
  wa -> red
  nt -> green
  sa -> blue
  q -> red
  nsw -> green
  v -> red
  t -> red
Total valid colourings with 3 colours: 18
*/
