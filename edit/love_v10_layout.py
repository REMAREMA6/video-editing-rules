# Layout tweaks for version 10, applied to love_v10.py after love_v10_make.py has written it.
# Letter coordinates are in the draft's own units (x of 1080, y of 1200); the script scales them by 0.9.
s = open("love_v10.py").read()
def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)
# the bicycle kick: letters sit behind the raised leg
rep('"kick":"front"', '"kick":"behind"')
rep("(100,270,150,12),(230,235,150,6),(365,220,150,0),(500,220,150,-6)", "(259,384,150,10),(400,384,150,5),(540,384,150,-5),(691,384,150,-10)")
# the Siuu shot: move the right-hand letters out so the hand no longer hides the E
rep("(830,420,190,-8),(815,650,190,8)", "(930,420,190,-8),(940,650,190,8)")
# the welcome shot: keep the E clear of the shoulder
rep("(840,680,180,-8)", "(910,680,180,-8)")
open("love_v10.py", "w").write(s)
