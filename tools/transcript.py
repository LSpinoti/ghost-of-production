#!/usr/bin/env python3
"""Make a readable transcript from `openclaw sessions export-trajectory`. transcript.py EXPORT_DIR > transcript.md
Long outputs are shortened and marked. Hidden reasoning isn't in the export's text and isn't included."""
import json,sys,re
B=json.load(open(sys.argv[1]+"/session-branch.json")); out=[]
def cut(s,n):
    s=s.strip(); return s if len(s)<=n else s[:n]+f"\n[... {len(s)-n:,} more characters]"
def walk(o):
    if isinstance(o,dict):
        if o.get("role") in("user","assistant","toolResult","tool") and "content" in o: yield o; return
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for m in walk(B.get("entries",B)):
    c=m["content"]; c=[{"type":"text","text":c}] if isinstance(c,str) else c
    for p in c:
        t=p.get("type")
        if t=="text" and p["text"].strip():
            if m["role"]=="user": out.append("## You\n\n"+cut(p["text"],1500))
            elif m["role"]=="assistant": out.append("## The Ghost\n\n"+p["text"].strip())
            else: out.append("<details><summary>Result</summary>\n\n~~~~\n"+cut(p["text"],1500)+"\n~~~~\n</details>")
        elif t in("toolCall","tool_use"):
            a=p.get("arguments",p.get("input",{})); s=a.get("code") or a.get("command") if isinstance(a,dict) else str(a)
            out.append(f"**{p.get('name')}**\n\n~~~~js\n"+cut(s or json.dumps(a,indent=1),2500)+"\n~~~~")
print("\n\n".join(out))
