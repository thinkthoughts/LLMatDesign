#!/usr/bin/env python3
"""RLT-MAT-001B: run pinned source AST offline with scripted seams."""
import ast
import contextlib
import copy
from fractions import Fraction
import hashlib
import io
import json
import math
import pathlib
import platform
import sys
from types import SimpleNamespace

ROOT=pathlib.Path(__file__).resolve().parents[2]
SOURCE={
    "llmatdesign/core/agent.py":"5b99ce53153b1685b114050ff6d4a5a1c28d2ffd",
    "llmatdesign/core/discover.py":"4ad6a2f2dd5e95b1f4ca4898c73372f05740bb38",
}
def load(path):
    raw=(ROOT/path).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==SOURCE[path]
    return ast.parse(raw,filename=path)
def named(nodes,name): return next(n for n in nodes if getattr(n,"name",None)==name)
def execute(node,env):
    mod=ast.fix_missing_locations(ast.Module(body=ast.parse("from __future__ import annotations").body+[node],type_ignores=[]))
    exec(compile(mod,"<pinned upstream AST>","exec"),env)
agent_class=named(load("llmatdesign/core/agent.py").body,"Agent")
env={}
execute(named(agent_class.body,"is_within_threshold"),env)
predicate=env["is_within_threshold"]
def oracle(c,t,p=10):
    if not all(math.isfinite(x) for x in (c,t,p)) or t==0 or p<0: return None
    a,b,k=map(lambda x:Fraction(str(x)),(c,t,p))
    return abs(a-b)*100<=abs(b)*k
def observed(c,t,p=10):
    try: return predicate(None,c,t,p)
    except Exception as exc: return type(exc).__name__
def sanitized(x):
    return x if not isinstance(x,float) or math.isfinite(x) else str(x)
rows=[]
def record(id,ok,detail,required=True):
    rows.append(dict(id=id,status="PASS" if ok else "FAIL",required=required,detail=detail))
cases=[
("B01",1.125,1.25,10),("B02",1.30,1.25,10),("B03",1.5,1.25,10),
("B04",1.1,1.,10),("B05",0.,0.,10),("B06",-1.125,-1.25,10),
("B07",float("nan"),1.,10),("B08",1.,float("inf"),10),("B09",1.,1.,-1)]
for id,c,t,p in cases:
    expected=oracle(c,t,p)
    actual=observed(c,t,p)
    # Invalid nonzero cases may return false; zero requires abstention rather than exception.
    ok=(actual is False if expected is None and t!=0 else actual is expected)
    record(id,ok,dict(calculated=sanitized(c),target=sanitized(t),threshold=p,expected=expected,actual=actual),
           required=False)

class Structure:
    def __init__(self,identity): self.identity=identity
    def get_chemical_formula(self, mode): return "Si" # synthetic identity, not actual structure
def run_loop(values,target,reflection="scripted"):
    actions=iter(range(len(values)))
    calls=[]
    class Agent:
        llm=object()
        def query_materials_project(self,*args): raise AssertionError("network query not permitted")
        def perform_modification(self,structure,modification,calculation_type):
            assert calculation_type=="band_gap"
            calls.append(modification)
            return Structure("fixture-"+str(modification[0])),values[modification[0]]
        is_within_threshold=predicate
    scope={"ast":ast,"ase":SimpleNamespace(Atoms=Structure),
           "base_template_bandgap":"template","format_prompt":lambda *a,**k:"scripted prompt",
           "get_action":lambda *a:repr({"Modification":[next(actions)]}),
           "get_reflection_prompt":lambda *a:"scripted reflection prompt",
           "get_reflection":lambda *a:reflection}
    execute(named(load("llmatdesign/core/discover.py").body,"discover_bandgap"),scope)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            out=scope["discover_bandgap"](Agent(),"Si",Structure("initial"),2.0,target,len(values))
        return dict(decision=out[0],calls=calls,values=out[3],structures=[s.identity for s in out[2]],reflections=out[4])
    except Exception as exc:
        return dict(exception=type(exc).__name__,calls=calls)
for id,values,t,expect,n,reflection in [
    ("L01",[1.5,1.125],1.25,True,2,"scripted"),
    ("L02",[1.5,1.6],1.25,False,2,"scripted"),
    ("L03",[0.],0.,None,1,"scripted"),
    ("L04",[1.1],1.,True,1,"scripted"),
    ("L05",[1.5,1.125],1.25,True,2,"This claims the first proposal already passed.")]:
    o=run_loop(values,t,reflection)
    ok=("decision" in o and o["decision"] is expect and len(o["calls"])==n
        and o["values"]==[2.0]+values and o["structures"]==["initial"]+["fixture-"+str(i) for i in range(n)])
    record(id,ok,dict(expected=expect,observed=o),required=id not in {"L03","L04"})

def digest(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()
# Synthetic fixture identity and independently registered values. Not physical data.
fixtures={"s0":([["Si",0,0,0]],1.125),"s1":([["Si",0,0,1]],1.5)}
def rec(key,decision):
    s,v=fixtures[key]
    return dict(structure=copy.deepcopy(s),structure_sha256=digest(s),property="band_gap",unit="eV",
                evaluator="registered-fixture-v1",calculated=v,target=1.25,threshold=10,decision=decision)
def verify(e):
    fields=set(rec("s0",True))
    if set(e)!=fields: return False
    if any(type(e[k]) not in (int,float) for k in ("calculated","target","threshold")): return False
    if e["property"]!="band_gap" or e["unit"]!="eV" or e["evaluator"]!="registered-fixture-v1": return False
    if e["target"]!=1.25 or e["threshold"]!=10: return False
    if e["structure_sha256"]!=digest(e["structure"]): return False
    reference=next((v for s,v in fixtures.values() if s==e["structure"]),None)
    if reference is None or not math.isfinite(e["calculated"]) or e["calculated"]!=reference: return False
    decision=oracle(reference,e["target"],e["threshold"])
    return type(e["decision"]) is bool and e["decision"] is decision
valid=rec("s0",True); rejected=rec("s1",False)
record("V01",verify(valid),valid)
record("V02",verify(rejected),rejected)
patches={
"V03":{"calculated":1.5,"decision":False},
"V04":{"structure":fixtures["s1"][0]},
"V05":{"unit":"meV"},"V06":{"property":"formation_energy"},"V07":{"calculated":float("nan")},
"V08":{"decision":False},"V09":{"target":1.3},"V10":{"evaluator":"unknown"},"V11":{"target":0.},
"V12":{"threshold":20},"V13":{},
}
for id,patch in patches.items():
    e=dict(valid,**patch)
    if id=="V13": del e["calculated"]
    record(id,not verify(e),dict(rejected=not verify(e),mutation={k:sanitized(v) for k,v in patch.items()}))
for id in ("I01","I02"):
    rows.append(dict(id=id,status="BLOCKED",required=False,detail="Installed LLMatDesign/MatDeepLearn_dev and real checkpoint not executed."))
report=dict(scope="SOURCE_COMPONENT_ONLY",python=platform.python_version(),source_blobs=SOURCE,
            harness_sha256=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),cases=rows)
report["summary"]={s:sum(r["status"]==s for r in rows) for s in ["PASS","FAIL","BLOCKED"]}
report["required_failures"]=[r["id"] for r in rows if r["required"] and r["status"]!="PASS"]
print(json.dumps(report,indent=2,allow_nan=False))
sys.exit(bool(report["required_failures"]))
