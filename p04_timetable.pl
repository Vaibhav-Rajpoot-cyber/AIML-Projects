:- initialization(main, main).

faculty(rao, ai).
faculty(sharma, dbms).
faculty(iyer, networks).
faculty(gupta, maths).

class(monday, 9, ai, rao, room101).
class(monday, 10, dbms, sharma, room102).
class(monday, 11, networks, iyer, lab1).
class(tuesday, 9, maths, gupta, room101).
class(tuesday, 10, ai, rao, lab2).
class(wednesday, 9, dbms, sharma, lab1).
class(wednesday, 11, networks, iyer, room102).
class(thursday, 10, maths, gupta, room103).

faculty_schedule(Faculty, Day, Time, Subject, Room) :-
    class(Day, Time, Subject, Faculty, Room).

subject_room(Subject, Room) :-
    class(_, _, Subject, _, Room).

room_schedule(Room, Day, Time, Subject) :-
    class(Day, Time, Subject, _, Room).

faculty_for_subject(Subject, Faculty) :-
    faculty(Faculty, Subject).

room_clash(Room, Day, Time) :-
    class(Day, Time, S1, _, Room),
    class(Day, Time, S2, _, Room),
    S1 @< S2.

faculty_free(Faculty, Day, Time) :-
    faculty(Faculty, _),
    member(Time, [9, 10, 11]),
    member(Day, [monday, tuesday, wednesday, thursday]),
    \+ class(Day, Time, _, Faculty, _).

main :-
    writeln('Classes of rao:'),
    forall(faculty_schedule(rao, D, T, S, R), format('  ~w ~w:00 ~w in ~w~n', [D, T, S, R])),
    writeln('Rooms used for networks:'),
    forall(setof(R, subject_room(networks, R), Rs), format('  ~w~n', [Rs])),
    writeln('Schedule of lab1:'),
    forall(room_schedule(lab1, D, T, S), format('  ~w ~w:00 ~w~n', [D, T, S])),
    format('Faculty for dbms: '),
    forall(faculty_for_subject(dbms, F), format('~w ', [F])), nl,
    ( room_clash(_, _, _) -> writeln('Room clash found') ; writeln('No room clashes') ),
    writeln('Free slots of gupta on monday:'),
    forall(faculty_free(gupta, monday, T), format('  ~w:00~n', [T])).

/*
OUTPUT:

Classes of rao:
  monday 9:00 ai in room101
  tuesday 10:00 ai in lab2
Rooms used for networks:
  [lab1,room102]
Schedule of lab1:
  monday 11:00 networks
  wednesday 9:00 dbms
Faculty for dbms: sharma 
No room clashes
Free slots of gupta on monday:
  9:00
  10:00
  11:00
*/
