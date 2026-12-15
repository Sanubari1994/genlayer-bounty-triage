import sys;sys.path.insert(0,'.')
# payout table mirror (contract imports genlayer runtime, test pure logic copy)
PAYOUT_PCT={"NONE":0,"LOW":2,"MEDIUM":10,"HIGH":35,"CRITICAL":100}
def payout_for(s,m): return m*PAYOUT_PCT.get(s,0)//100
assert payout_for("CRITICAL",100000)==100000
assert payout_for("HIGH",100000)==35000
assert payout_for("MEDIUM",100000)==10000
assert payout_for("LOW",100000)==2000
assert payout_for("NONE",100000)==0
assert payout_for("HIGH",999)==349
print("payout tests 6/6 PASS")
