# CS379 Final Project

All Python files forming USILang and previous tests are in the main folder. Sample USILang code is in the examples folder.

## To run a USILang file:
```
python run_event.py <filename>
```

### Examples:
```
python run_event.py examples/event.txt
python run_event.py examples/event_five.txt
```

#### Expected results
event.txt:
```
groups = 3
attendees = 15
```

event_five.txt:
```
groups = 5
attendees = 23
```

##PA Checks:
```
PA				Command
1 Grammar			python validate_bnf.py usilang.bnf
2 Lexer				python test_lexer.py
3 Parser			python test_parser.py
4 Names				python test_symtable.py
5 Scope				python test_scope_resolver.py
6 Frames			python test_frames.py
7 Parameters and closures	python test_parameters.py
8 Dispatch			python test_dispatcher.py
9 Heap				python test_gc.py
10 Channels			python test_channels.py
```

## Extension
The modulo operator % has been added to USILang.

#### Syntax
a % b

#### Function
returns the integer remainder when dividing a by b.

#### Example
10 % 3 returns 1.

Adding this required usilang.bnf, lexer.py, parser.py, and parameters.py to be updated. The grammar in usilang.bnf gives it equal precedence with
multiplication (*) and division (/), making it a possible term. In lexer.py, % was added to the master regex as PERCENT. In parser.py, PERCENT was
added to the types in parse_term, alongside STAR and SLASH. Like those, % is a BinOp. I also updated parse_factor to catch a missing number before
an operator. In parameters.py, a % b was added to the evaluate function to calculate and return the result. 

### Extension Tests:
```
python run_event.py examples/modulus.txt
```

```
Source code				Expected value
let a = 10;				# 10
let b = 3;				# 3
let mod = a % b;			# 1
let mod_add = 5 + 4 % 2;		# 5
let mod_mult = 4 * 3 % 10;		# 2
let mod_mult_paren = 4 * (3 % 10);	# 12 
```

#### Results
```
a = 10
b = 3
mod = 1
mod_add = 5
mod_mult = 2
mod_mult_paren = 12
```

### Syntax test for the modulo operator:
```
python test_extended_parser.py
```

## Negative cases
```
python test_negative_cases.py
```

These tests show rejection of invalid tokens, malformed grammar, undeclared names, duplicate declarations, and, for the modulus extension, division
by zero and a missing modulus (a % instead of a % b).

#### Results
```
examples/bad_token.txt failed with lexer.LexError: Unexpected char '@' at line 1 in tokenize in lexer.py
examples/bad_syntax.txt failed with parser.ParseError: Missing argument on Line 1. in parse_factor in parser.py
examples/bad_name.txt failed with symtable.SemanticError: Variable 'group' is undefined. in resolve in symtable.py
examples/duplicate.txt failed with symtable.SemanticError: Duplicate declaration 'groups' at line 2, previously declared at line 1. in define in symtable.py
examples/zero_modulus.txt failed with builtins.ZeroDivisionError: integer division or modulo by zero in <lambda> in parameters.py
examples/bad_modulus.txt failed with parser.ParseError: Missing argument on Line 1. in parse_factor in parser.py
```

## Timing
To time code execution:
```
python run_event.py <filename> --timed
```

Example:
```
python run_event.py examples/time_test.txt --timed
```

#### Results
The input is in time_test.txt, which consists of 104 assignments with various mathematical statements as the values, some involving
numbers and others involving variables. The output is below.

```
Total tokenization time: 0.9343000128865242 ms.
Total parse time: 0.4261997528374195 ms.
Total check time: 0.11229980736970901 ms.
Total running time: 0.1718001440167427 ms.
Python version: 3.10.11 (tags/v3.10.11:7d4cc5a, Apr  5 2023, 00:38:17) [MSC v.1929 64 bit (AMD64)]
a = 12
b = 8
c = 25
d = 4
e = 16
f = 7
g = 30
h = 3
i = 19
j = 11
k = 20
l = 21
m = 32
n = 10.0
o = 3
p = 41
q = 22.0
r = 123
s = 25.0
t = 24.6
u = 112
v = 46
w = -27
x = 10.333333333333334
y = 1
z = 185
aa = 42
bb = 17
cc = 59
dd = 118
ee = 103
ff = 34.333333333333336
gg = 219.33333333333334
hh = 2.333333333333343
ii = 177
jj = 118
kk = 59.0
ll = 61.33333333333334
mm = 245.33333333333337
nn = 142.33333333333337
oo = 7.333333333333371
pp = 96.66666666666686
qq = 32.222222222222285
rr = -29.111111111111057
ss = 70.88888888888894
tt = 4.888888888888943
uu = 34.2222222222226
vv = 110.88888888888945
ww = 27.722222222222364
xx = 71.44444444444473
yy = 6.444444444444727
zz = 251.7777777777781
aaa = 55
bbb = 23
ccc = 78
ddd = 234
eee = 194
fff = 38.8
ggg = 290.5777777777781
hhh = 1.577777777778124
iii = 78.0
jjj = 312.0
kkk = 78.0
lll = 79.57777777777812
mmm = 3.577777777778124
nnn = 21.466666666668743
ooo = 215.46666666666874
ppp = 30.780952380952677
qqq = 63.78095238095268
rrr = 51.78095238095268
sss = 103.56190476190535
ttt = 11.561904761905353
uuu = 79.68571428571606
vvv = 15.937142857143211
www = 29.403809523811958
xxx = 0.4038095238119581
yyy = 1.6152380952478325
zzz = 78.61523809524783
aaaa = 26.20507936508261
bbbb = 8.20507936508261
cccc = 8.20507936508261
dddd = 208.2050793650826
eeee = 52.05126984127065
ffff = 156.15380952381196
gggg = 77.53857142856413
hhhh = 102.53857142856413
iiii = 28.538571428564126
jjjj = 192.69285714282063
kkkk = 96.34642857141031
llll = 6.346428571410314
mmmm = 22.756587301575536
nnnn = 22.756587301575536
oooo = 145.75658730157554
pppp = 291.51317460315107
qqqq = 97.17105820105036
rrrr = 47.17105820105036
ssss = 64.17105820105036
tttt = 21.171058201050357
uuuu = 164.68423280420143
vvvv = 32.93684656084029
wwww = 131.93684656084028
xxxx = 67.93684656084028
yyyy = 20.93684656084028
zzzz = 62.81053968252084
```

## Load testing
PA9 (gc_heap.py) and PA10 (channels.py) can be tested with:
```
python run_event.py --pa
```

### Heap test
The heap test for PA9 allocates 1000 nodes and then releases them. It then uses the code from test_gc to allocate two
cyclical references and checks that the live count remains 2.

#### Results for heap testing
```
Testing PA 9 - GCHeap...
Heap stress test: 1000 expected before and 0 after
Peak live count: 1000
Live count after release: 0
Cyclical references: 2 expected
Peak live count: 2
Live count after release: 2
```

For the first test, all the nodes are separately allocated and properly released, giving the expected counts of 1000 and 0.
In the second test, both nodes refer to each other so this forms a cycle. Even if no other objects refer to them, the count
remains at 1 for each, so the garbage collector cannot remove them. It only removes objects with a reference count of 0, and
these both have 1, keeping each other alive.

### Channel test

This uses the stress test from test_channels.py, which in this implementation has been modified to make the channel capacity
an argument. The default is 1, which leaves the previous test cases from PA10 unchanged. It runs the test three times, for
a channel capacity of 1, 5, and 10.

#### Results for channel testing
```
Testing PA 10 - Channels...
  [PASS] every one of 100000 values delivered exactly once
  [PASS] no handle was delivered twice
  [PASS] GCHeap is fully drained after the run (no leaked references, nothing left buffered)
Channel capacity: 1
Message count: 100000
Elapsed time: 6.114950000308454 s
Throughput: 16353.363477208439 messages per second
  [PASS] every one of 100000 values delivered exactly once
  [PASS] no handle was delivered twice
  [PASS] GCHeap is fully drained after the run (no leaked references, nothing left buffered)
Channel capacity: 5
Message count: 100000
Elapsed time: 1.5285684997215867 s
Throughput: 65420.68609827691 messages per second
  [PASS] every one of 100000 values delivered exactly once
  [PASS] no handle was delivered twice
  [PASS] GCHeap is fully drained after the run (no leaked references, nothing left buffered)
Channel capacity: 10
Message count: 100000
Elapsed time: 0.8799586999230087 s
Throughput: 113641.69705777035 messages per second
```

#### Bottleneck
The largest bottleneck is with a channel capacity of 1, taking over 6 seconds to run. This is because the producer must wait on the consumer
since the buffer is full once the producer produces. Likewise, the consumer must wait on the producer, since the buffer is empty after the
consumer consumes. They have to take turns, with locking and waiting every time. With additional buffer capacity, both the producer and
consumer can continue working and block much less often.

Using the values above, the throughput was 4.00 times greater with a channel capacity of 5, and 6.95 times greater with a capacity of 10.

### AI Usage
ChatGPT was used to ask about concepts and occasionally to look up proper Python syntax for ideas or structures I wanted to create.
Some debugging was done for gc_heap.py and parameters.py, particularly revising the bind_parameters function. The examples in time_test.txt
were generated with a prompt to give around 100 examples of assignments using 0 or more mathematical operators, some with numbers and
others with variables.
