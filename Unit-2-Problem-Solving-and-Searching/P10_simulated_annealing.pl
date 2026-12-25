% Practical 10: Simulated Annealing vs Hill Climbing

% Landscape: local peak at position 2, global peak at position 8
values([1,4,6,4,2,3,5,8,10,7]).
value(I, V) :- values(L), nth0(I, L, V).

neighbour(X, N) :- L is max(0, X - 1), R is min(9, X + 1), random_member(N, [L, R]).

hill(X, Best) :-
    value(X, V),
    ( member(D, [-1, 1]), N is X + D, value(N, W), W > V -> hill(N, Best) ; Best = X ).

anneal(_, T, Best, Best) :- T < 0.01, !.
anneal(X, T, Best, Result) :-
    neighbour(X, N), value(X, V), value(N, W), D is W - V,
    ( (D >= 0 ; random_float < exp(D / T)) -> Next = N ; Next = X ),
    value(Next, NV), value(Best, BV),
    ( NV > BV -> NewBest = Next ; NewBest = Best ),
    T1 is T * 0.99,
    anneal(Next, T1, NewBest, Result).

main :-
    set_random(seed(42)),
    hill(0, H), value(H, HV), format("Hill climbing: position ~w, value ~w~n", [H, HV]),
    anneal(0, 20.0, 0, S), value(S, SV), format("Simulated annealing: position ~w, value ~w~n", [S, SV]).
