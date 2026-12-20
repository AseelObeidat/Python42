
import sys
import re

if len(sys.argv) == 3:
    keyword = sys.argv[1]
    sentence = sys.argv[2]

    count = len(re.findall(re.escape(keyword), sentence))

    if count > 0:
        print(count)
    else:
        print("none")
else:
    print("none")
