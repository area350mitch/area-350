# usage: lk.sh name shots
CO=${CO:-/home/claude/co2} CITY=${CITY-1} PORT=8403 timeout 115 python3 look1.py $1 "$2" 2>&1 | grep -v "stall\|ERR_FAILED\|^\[agent\|^- acc\|^If a\|^Allow\|^Use the\|photo" | cut -c1-250
python3 -c "
import cv2,numpy as np,json,sys
n=len(json.loads(sys.argv[2]));I=[cv2.imread(f'{sys.argv[1]}{i}.png') for i in range(n)]
cv2.imwrite(sys.argv[1]+'.jpg',np.vstack(I) if I[0].shape[1]>I[0].shape[0] else np.hstack(I))" $1 "$2"
