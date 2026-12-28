:- initialization(main, main).

student(asha).
student(ravi).
student(meera).
student(karan).

course(ai).
course(dbms).
course(networks).

faculty(rao).
faculty(sharma).

enrolled(asha, ai).
enrolled(asha, dbms).
enrolled(ravi, ai).
enrolled(meera, networks).
enrolled(karan, dbms).
enrolled(karan, networks).

teaches(rao, ai).
teaches(rao, dbms).
teaches(sharma, networks).

classmates(X, Y) :-
    enrolled(X, C),
    enrolled(Y, C),
    X \= Y.

taught_by(Student, Faculty) :-
    enrolled(Student, Course),
    teaches(Faculty, Course).

main :-
    write('Students enrolled in ai:'), nl,
    forall(enrolled(S, ai), (write('  '), write(S), nl)),
    write('Courses taken by karan:'), nl,
    forall(enrolled(karan, C), (write('  '), write(C), nl)),
    write('Classmates of asha:'), nl,
    forall(classmates(asha, X), (write('  '), write(X), nl)),
    write('Faculty teaching asha:'), nl,
    forall(setof(F, taught_by(asha, F), Fs), (write('  '), write(Fs), nl)),
    ( enrolled(meera, ai) -> write('meera is in ai') ; write('meera is not in ai') ), nl.

/*
OUTPUT:

Students enrolled in ai:
  asha
  ravi
Courses taken by karan:
  dbms
  networks
Classmates of asha:
  ravi
  karan
Faculty teaching asha:
  [rao]
meera is not in ai
*/
