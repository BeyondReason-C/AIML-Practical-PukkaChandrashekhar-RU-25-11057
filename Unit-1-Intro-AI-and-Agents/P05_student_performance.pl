% Practical 5: Student Performance Analysis

marks(amit, 92).
marks(priya, 68).
marks(rahul, 31).
marks(neha, 80).

result(S, topper)  :- marks(S, M), M >= 75.
result(S, average) :- marks(S, M), M >= 40, M < 75.
result(S, fail)    :- marks(S, M), M < 40.

main :- forall(result(S, R), format("~w: ~w~n", [S, R])).
