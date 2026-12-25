# Unit 3 Knowledge Representation

## Practical 13: Blocks World

```
Stack A-B-C: valid
  clear: ['A']
  on table: ['C']
A and B both on C: invalid
A on B, B on A: invalid
```

## Practical 14: Course Advisory System

```
['ai', 'maths', 'python'] -> ['Machine Learning', 'Data Analytics']
['design', 'web'] -> ['Web Development']
['music'] -> No matching elective
```

## Practical 15: Resolution and Unification in FOL

```
Mortal(Socrates) proved: True
Mortal(Zeus) proved: False
```

## Practical 16: Semantic Network with Forward Chaining

```
Inferred: bird can breathe
Inferred: canary can breathe
Inferred: canary has wings
Inferred: canary is_a animal
```

## Practical 17: Legal Eligibility Checker

```
Amit {'vote': 'eligible', 'drive': 'eligible', 'work': 'eligible'}
Priya {'vote': 'not eligible', 'drive': 'not eligible', 'work': 'eligible'}
Rahul {'vote': 'not eligible', 'drive': 'not eligible', 'work': 'not eligible'}
```

## Practical 18: Car Fault Diagnosis Expert System

```
['engine_not_starting', 'lights_off'] -> ['Battery is dead']
['brake_noise', 'coolant_low', 'overheating'] -> ['Coolant leak', 'Brake pads are worn']
['flat_seat'] -> Unknown fault, visit a mechanic
```
