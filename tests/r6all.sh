cd /home/claude/cotest; for P in $1; do CO=/home/claude/co3 PORT=$2 timeout $3 python3 rec6.py $P $4 > r6$P.log 2>&1; done
