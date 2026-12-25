% Practical 8: A* Search

% edge(From, To, Cost), h(Node, Estimate to goal g)
edge(a, b, 1). edge(a, c, 4). edge(b, d, 5). edge(b, e, 12).
edge(c, f, 2). edge(d, g, 3). edge(e, g, 2). edge(f, g, 3).
h(a, 7). h(b, 6). h(c, 4). h(d, 3). h(e, 2). h(f, 2). h(g, 0).

astar(Start, Goal, Path, Cost) :-
    h(Start, H), search([H-0-[Start]], Goal, [], Cost, R), reverse(R, Path).

search([_-C-[Goal|P]|_], Goal, _, C, [Goal|P]) :- !.
search([_-_-[N|_]|Open], Goal, Closed, Cost, Result) :-
    memberchk(N, Closed), !,
    search(Open, Goal, Closed, Cost, Result).
search([_-C-[N|P]|Open], Goal, Closed, Cost, Result) :-
    findall(F-C1-[M,N|P],
            (edge(N, M, W), h(M, H), C1 is C + W, F is C1 + H),
            Children),
    append(Open, Children, All),
    msort(All, Sorted),
    search(Sorted, Goal, [N|Closed], Cost, Result).

main :- astar(a, g, P, C), format("Optimal path: ~w  Cost: ~w~n", [P, C]).
