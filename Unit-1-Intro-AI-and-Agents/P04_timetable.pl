% Practical 4: College Timetable Knowledge Base

% class(Day, Time, Subject, Faculty, Room)
class(monday, '09:00', ai, dr_sharma, r101).
class(monday, '10:00', python, ms_verma, lab1).
class(tuesday, '09:00', statistics, mr_khan, r102).
class(wednesday, '11:00', ai, dr_sharma, lab2).

teaches(F, S) :- class(_, _, S, F, _).

main :-
    forall(class(monday, T, S, F, R), format("Monday ~w: ~w by ~w in ~w~n", [T, S, F, R])),
    setof(S, teaches(dr_sharma, S), L), format("dr_sharma teaches: ~w~n", [L]),
    findall(D-T-R, class(D, T, ai, _, R), A), format("AI classes: ~w~n", [A]).
