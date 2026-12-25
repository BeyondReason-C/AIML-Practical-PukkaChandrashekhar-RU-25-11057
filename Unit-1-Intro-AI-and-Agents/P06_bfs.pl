% Practical 6: Breadth-First Search

edge(a, b). edge(a, c). edge(b, d). edge(c, e). edge(d, g). edge(e, f). edge(f, g).
connected(X, Y) :- edge(X, Y) ; edge(Y, X).

bfs(Start, Goal, Path) :- search([[Start]], Goal, [Start], R), reverse(R, Path).

search([[Goal|P]|_], Goal, _, [Goal|P]) :- !.
search([[N|P]|Queue], Goal, Visited, Result) :-
    findall(M, (connected(N, M), \+ memberchk(M, Visited)), Found),
    sort(Found, Next),
    findall([M,N|P], member(M, Next), Paths),
    append(Queue, Paths, NewQueue),
    append(Visited, Next, NewVisited),
    search(NewQueue, Goal, NewVisited, Result).

main :- bfs(a, g, P), format("Shortest path: ~w~n", [P]).
