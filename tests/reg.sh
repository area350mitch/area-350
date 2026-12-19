export CO=/home/claude/co2 PORT=8410
for t in t10 b1 b2 b8 n1 w1 h1 f1 f2 f3 q1 q2 land; do echo "== $t"; timeout 300 python3 $t.py 2>&1 | grep -a "PASS\|FAIL\|^ERR\|Error" | grep -v "ERR_FAILED" | grep -v "^PASS" ; done; echo ALLDONE
