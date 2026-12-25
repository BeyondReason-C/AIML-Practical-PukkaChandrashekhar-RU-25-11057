% Practical 9: Hill Climbing

% Maximise f(x) = -(x - 7)^2 + 49 over the integers
f(X, Y) :- Y is -(X - 7) * (X - 7) + 49.

climb(X, Best) :-
    f(X, Y), L is X - 1, R is X + 1, f(L, YL), f(R, YR),
    ( YR > Y, YR >= YL -> format("Move to ~w~n", [R]), climb(R, Best)
    ; YL > Y           -> format("Move to ~w~n", [L]), climb(L, Best)
    ; Best = X ).

main :- climb(0, X), f(X, Y), format("Optimum x=~w, f(x)=~w~n", [X, Y]).
