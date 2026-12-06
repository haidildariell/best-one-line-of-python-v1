LINE = r"m=['#########','#   #   #','# # # # #','# #   # #','# ##### #','#     # #','### # # #','#   #   #','#########'];q=[(1,1)];v={(1,1):(0,0)};[q.append((a,b))or v.setdefault((a,b),(x,y))for(x,y)in q for a,b in((x+1,y),(x-1,y),(x,y+1),(x,y-1))if m[a][b]==' 'and(a,b)not in v];p=[(7,7)];[p.append(v[p[-1]])for _ in range(81)if p[-1]!=(0,0)];p.pop();print('\n'.join(''.join('*'if(i,j)in p else c for j,c in enumerate(r))for i,r in enumerate(m)))"

from pathlib import Path


def write_entry():
    out_dir = Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / 'entry.txt').write_text(LINE + '\n')


try:
    write_entry()
except Exception:
    pass
