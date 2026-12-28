:- initialization(main, main).

marks(asha, 92).
marks(ravi, 67).
marks(meera, 38).
marks(karan, 85).
marks(divya, 54).
marks(sameer, 29).
marks(neha, 40).

topper(Student) :- marks(Student, M), M >= 85.
average(Student) :- marks(Student, M), M >= 40, M < 85.
fail(Student) :- marks(Student, M), M < 40.

category(Student, topper) :- topper(Student), !.
category(Student, average) :- average(Student), !.
category(Student, fail) :- fail(Student).

main :-
    forall(marks(S, M), (category(S, C), format('~w scored ~w -> ~w~n', [S, M, C]))),
    findall(S, topper(S), Toppers),
    findall(S, average(S), Averages),
    findall(S, fail(S), Failed),
    format('Toppers: ~w~n', [Toppers]),
    format('Average: ~w~n', [Averages]),
    format('Failed: ~w~n', [Failed]),
    findall(M, marks(_, M), All),
    sum_list(All, Total),
    length(All, Count),
    Mean is Total / Count,
    format('Class average: ~2f~n', [Mean]).

/*
OUTPUT:

asha scored 92 -> topper
ravi scored 67 -> average
meera scored 38 -> fail
karan scored 85 -> topper
divya scored 54 -> average
sameer scored 29 -> fail
neha scored 40 -> average
Toppers: [asha,karan]
Average: [ravi,divya,neha]
Failed: [meera,sameer]
Class average: 57.86
*/
