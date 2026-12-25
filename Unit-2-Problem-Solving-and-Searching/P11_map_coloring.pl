% Practical 11: Map Coloring as CSP

% Variables: regions of Australia. Domain: 3 colors. Constraint: neighbours differ.
color(red). color(green). color(blue).

coloring([wa=WA, nt=NT, sa=SA, q=Q, nsw=NSW, v=V, t=T]) :-
    color(WA), color(NT), WA \== NT,
    color(SA), SA \== WA, SA \== NT,
    color(Q), Q \== NT, Q \== SA,
    color(NSW), NSW \== Q, NSW \== SA,
    color(V), V \== SA, V \== NSW,
    color(T).

main :- coloring(S), !, format("Solution: ~w~n", [S]).
