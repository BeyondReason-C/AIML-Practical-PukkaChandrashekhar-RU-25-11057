% Practical 2: Arithmetic, Factorial and Fibonacci

arithmetic(A, B) :-
    S is A + B, D is A - B, P is A * B,
    format("Sum=~w Difference=~w Product=~w~n", [S, D, P]),
    ( B =\= 0 -> Q is A / B, format("Quotient=~w~n", [Q]) ; writeln("Cannot divide by zero") ).

factorial(0, 1).
factorial(N, F) :- N > 0, M is N - 1, factorial(M, G), F is N * G.

fib(0, 0).
fib(1, 1).
fib(N, F) :- N > 1, A is N - 1, B is N - 2, fib(A, X), fib(B, Y), F is X + Y.

main :-
    arithmetic(20, 4),
    factorial(5, F), format("Factorial of 5 = ~w~n", [F]),
    findall(X, (between(0, 9, I), fib(I, X)), L), format("Fibonacci: ~w~n", [L]).
