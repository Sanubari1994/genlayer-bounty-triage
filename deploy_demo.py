import json,os
from genlayer_py import create_account,create_client
from genlayer_py.chains import studionet
base=os.path.dirname(os.path.abspath(__file__))
account=create_account(open(os.path.expanduser("~/.genlayer-portal/agent-wallet.key")).read().strip())
client=create_client(chain=studionet,account=account)
bal=client.get_balance(account.address)
if bal<10*10**18: client.fund_account(account.address,100*10**18)
est=client.estimate_transaction_fees({"leaderTimeunitsAllocation":125,"validatorTimeunitsAllocation":250,"executionBudgetPerRound":100000000000000,"totalMessageFees":0,"appealRounds":1,"rotations":[1,1]})
fees={"distribution":est["distribution"],"feeValue":est["feeValue"]}
tx=client.deploy_contract(open(os.path.join(base,"bounty_triage.py")).read(),account=account,fees=fees)
tx=tx.hex() if hasattr(tx,"hex") else str(tx);print("deploy",tx,flush=True)
receipt=client.wait_for_finalization(tx)
addr=None
def find(o):
 global addr
 if isinstance(o,dict):
  for k,v in o.items():
   if k in ("contract_address","contractAddress","address") and isinstance(v,str) and v.startswith("0x") and len(v)==42: addr=v
   find(v)
 elif isinstance(o,list):
  for v in o: find(v)
addr=json.loads(json.dumps(receipt,default=str)).get("to_address");print("contract",addr)
def write(fn,args):
 t=client.write_contract(addr,fn,account=account,args=args,fees=fees);t=t.hex() if hasattr(t,"hex") else str(t)
 print(fn,t,flush=True);client.wait_for_finalization(t);return t
txs=[tx]
txs.append(write("submit_report",["Vault share inflation via first-depositor donation","Vault.deposit","Attacker deposits 1 wei, donates large amount directly to vault, next victim deposit mints 0 shares and attacker redeems victim funds. All user deposits at risk.","Fork test: attacker deposit 1 wei, transfer 10000 tokens to vault, victim deposits 5000, victim shares=0, attacker withdraws ~15000. PoC passes 3/3.",True,100000]))
txs.append(write("triage",[1]))
txs.append(write("submit_report",["Oracle price can move","PriceOracle","Price sometimes changes, maybe users lose money.","No reproduction, this is known intended oracle behaviour documented in program known-issues.",False,100000]))
txs.append(write("triage",[2]))
out={"contract":addr,"txs":txs,"reports":[json.loads(client.read_contract(addr,"get_report",args=[i])) for i in (1,2)],"stats":json.loads(client.read_contract(addr,"get_stats",args=[]))}
print(json.dumps(out,indent=2));json.dump(out,open(os.path.join(base,"demo_result.json"),"w"),indent=2)
