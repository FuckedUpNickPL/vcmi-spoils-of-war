# ARCHIWUM: wycofany wariant osobnej panoramy. Nie używać do produkcji.
"""Castle menu proposal, isolated from the installed mod."""
from copy import deepcopy
def extend(hall):
    rows=deepcopy(hall)
    assert rows[1][0]==['marketplace','resourceSilo'] and len(rows[2])==2
    rows[2].extend([['academy1','academy2','academy3'],[rows[1][0].pop()]])
    next_steps={'capitol':['royalPalace'],'marketplace':['tradeCenter'],
                'castle':['greatCitadel'],'dwellingUpLvl4':['royalBarracks'],
                'dwellingUpLvl7':['legendaryDwelling','dwellingExpansion1','dwellingExpansion2']}
    for row in rows:
        for cell in row:cell.extend(next_steps.pop(cell[-1],[]))
    assert not next_steps
    coords={}
    for i,row in enumerate(rows):
        for j,cell in enumerate(row):
            x=400-77*len(row)-20*(len(row)-1)+194*j
            y=35+104*i
            assert 0<=x<=800-154 and 0<=y<=556-92
            for key in cell:
                assert key not in coords
                coords[key]=[x+2,y+2,150,70]
    assert len(coords)==10+sum(len(c) for r in hall for c in r)
    return dict(status='proposal',hallSlots=rows,iconRect=coords)
