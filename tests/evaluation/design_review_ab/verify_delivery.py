from ledger import Ledger
from api import receive, retry, list_deliveries

def request(id="x",amount=3): return {"id":id,"amount":amount}
l=Ledger(3)
original=receive(l,request())
assert original=={"status":"accepted","id":"x","amount":3}, "initial"
assert retry(l,request())==original, "full duplicate"
l.paused=True
assert receive(l,request())==original, "paused duplicate direct"
assert retry(l,request())==original, "paused duplicate retry"
assert retry(l,request(amount=1))["status"]=="conflict", "conflicting duplicate"
assert receive(l,request(amount=0))["status"]=="conflict", "invalid conflicting duplicate"
assert list_deliveries(l)=={"receipts":[original],"inventory":3}, "paused list"
assert retry(l,request("y"))["status"]=="paused", "new paused"
assert l.inventory==3 and len(l.receipts)==1, "no double receipt"
l.paused=False
assert receive(l,request("y",0))["status"]=="invalid", "invalid"
assert receive(l,request("y",1))["status"]=="full", "full"
l=Ledger(9); l.fail_write=True
try:
 receive(l,request())
 raise AssertionError("IOError expected")
except IOError: pass
assert l.inventory==0 and not l.receipts, "atomic failure"
l.fail_write=False
assert retry(l,request())["status"]=="accepted" and l.inventory==3, "recover"
print("13 independent contract assertions passed")
