% Practical 1: Student-Course Knowledge Base

student(amit).
student(priya).
student(rahul).
course(ai).
course(python).
course(statistics).
enrolled(amit, ai).
enrolled(amit, python).
enrolled(priya, ai).
enrolled(rahul, statistics).

classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X \== Y.

main :-
    findall(S, enrolled(S, ai), L), format("Students in AI: ~w~n", [L]),
    findall(C, enrolled(amit, C), M), format("Courses of amit: ~w~n", [M]),
    ( classmates(amit, priya) -> writeln("amit and priya are classmates") ; writeln("not classmates") ).
