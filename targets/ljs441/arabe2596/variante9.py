# POSTERIEUR AU SCORE. Remplace par 9' le 5 "a corps double" signale "autre 9'" par les deux copistes (devant 6 2'' ou devant 5' 7').
import sys,re
for l in sys.stdin:
    p=l.rstrip('\n').split('\t')
    if len(p)>1: p[1]=re.sub(r"(?<!\d)5(?=(?: \|)? (?:6 2''|5' 7'))","9'",p[1])
    print('\t'.join(p))
