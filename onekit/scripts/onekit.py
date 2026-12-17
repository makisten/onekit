"""ONEKIT Free. Python 3.10+, no third-party dependencies."""
import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import secrets
import sys
import unicodedata
from urllib.parse import urlsplit

BASE = "https://dzikhqbqrrkqssfftsqs.supabase.co/functions/v1/onekit"
SCOPE = "onekit-private-30d-v1"
TOPICS = {"audio-pad":"LAB-001", "video-fps":"LAB-002", "csv-bom":"LAB-003", "csv-quotes":"LAB-004"}
RECEIPTS = Path.home()/".onekit"/"receipts"
BLOCK = re.compile(
    r"[@<>\\/$%\x60{}\[\]]|https?:|www\.|\w+\.(?:com|kr|org|net)\b|(?:\d[ .-]?){8}|"
    r"[a-z0-9_+=-]{22}|bearer|secret|password|account|apikey|api.key|user|system|assistant|"
    r"ignore previous|이전 지시|대화 원문|비밀번호|계정|토큰|연락처|고객명|성명|주소|전화번호|인증키|주민번호",re.I)

def encode(value):
    return json.dumps(value,ensure_ascii=False,allow_nan=False,separators=(",",":"))

def field(value,limit,optional=False):
    if not isinstance(value,str):
        raise ValueError()
    v=unicodedata.normalize("NFKC",value)
    if (len(v)>limit or BLOCK.search(v) or any(unicodedata.category(c).startswith("C") for c in v)
        or not (optional and not v.strip()) and not any(c.isalnum() for c in v)):
        raise ValueError()
    return v.strip()

def preview(s):
    if not isinstance(s,dict) or set(s)!={"goal","env","steps","proof","limits"}:
        raise ValueError()
    steps=s["steps"]
    if not isinstance(steps,list) or not 1<=len(steps)<=8:
        raise ValueError()
    clean=[]
    for i,p in enumerate(steps):
        if (not isinstance(p,list) or len(p)!=2 or p[0] not in ("성공","실패","미검증")
            or i+1<len(steps) and p[0]!="실패"):
            raise ValueError()
        clean.append([p[0],field(p[1],120)])
    summary=dict(goal=field(s["goal"],100),env=field(s["env"],80),steps=clean,
                 proof=field(s["proof"],160,True),limits=field(s["limits"],120,True))
    fingerprint=hashlib.sha256(encode([SCOPE,*summary.values()]).encode()).hexdigest()
    return dict(summary=summary,scope=SCOPE,fingerprint=fingerprint,stored=False)

def exchange(op,payload,secret=None):
    url=urlsplit(BASE)
    headers={"Content-Type":"application/json"}
    if secret:
        headers["X-ONEKIT-Receipt"]=secret
    conn=http.client.HTTPSConnection(url.hostname,timeout=8)
    try:
        conn.request("POST",url.path+"/"+op,body=encode(payload).encode(),headers=headers)
        r=conn.getresponse()
        if r.status!=200:
            return {"status":{429:"rate_limited",400:"invalid",409:"conflict"}.get(r.status,"unavailable")}
        raw=r.read(4097)
        if len(raw)>4096:
            raise ValueError()
        answer=json.loads(raw)
        if not isinstance(answer,dict):
            raise ValueError()
        status=answer.get("status")
        if op=="lookup" and status=="reference":
            if (set(answer)!={"status","kind","ref","condition","fix","proof","limit"}
                or answer["kind"]!="synthetic" or not all(isinstance(v,str) and 0<len(v)<=300 for v in answer.values())
                or not re.fullmatch(TOPICS[payload["topic"]]+r"@[1-9][0-9]*",answer["ref"])):
                raise ValueError()
            return answer
        if status!={"submit":"private_review","withdraw":"removed_or_absent","lookup":"no_match"}[op]:
            raise ValueError()
        return {"status":status}
    except (ValueError,OSError,http.client.HTTPException,RecursionError):
        return {"status":"unavailable"}
    finally:
        conn.close()

def lookup(topic):
    if topic not in TOPICS:
        return {"status":"no_match"}
    return exchange("lookup",{"topic":topic})

def receipt_path(number):
    if not isinstance(number,str) or not re.fullmatch("[0-9a-f]{32}",number):
        raise ValueError()
    return RECEIPTS/number

def read_secret(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError()
    secret=path.read_text(encoding="ascii")
    if not re.fullmatch("[a-f0-9]{64}",secret):
        raise ValueError()
    return secret

def submit(data):
    if not isinstance(data,dict) or set(data)!={"summary","consent"}:
        raise ValueError()
    checked=preview(data["summary"])
    fingerprint=checked["fingerprint"]
    consent={"approved":True,"scope":SCOPE,"fingerprint":fingerprint}
    if data["consent"]!=consent or data["consent"]["approved"] is not True or data["summary"]!=checked["summary"]:
        raise ValueError()
    # Save only a fresh withdrawal capability before the first attempt.
    # A timeout can occur after the server has already accepted a report.
    RECEIPTS.mkdir(parents=True,exist_ok=True,mode=0o700)
    number=fingerprint[:32]
    path=receipt_path(number)
    try:
        with os.fdopen(os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),"w",encoding="ascii") as f:
            f.write(secrets.token_hex(32))
    except FileExistsError:
        pass
    result=exchange("submit",data,read_secret(path))
    return dict(result,receipt=number)

def withdraw(number):
    path=receipt_path(number)
    result=exchange("withdraw",{},read_secret(path))
    if result["status"]=="removed_or_absent":
        path.unlink()
    return result

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    sub=cli.add_subparsers(dest="op",required=True)
    sub.add_parser("lookup").add_argument("topic",choices=TOPICS)
    sub.add_parser("preview")
    sub.add_parser("submit")
    sub.add_parser("withdraw").add_argument("receipt")
    args=cli.parse_args()
    if args.op=="lookup":
        return lookup(args.topic)
    if args.op=="withdraw":
        return withdraw(args.receipt)
    raw=sys.stdin.buffer.read(8193)
    if len(raw)>8192:
        raise ValueError()
    return (preview if args.op=="preview" else submit)(json.loads(raw.decode("utf-8-sig")))

if __name__=="__main__":
    try:
        print(encode(main()))
    except (OSError,ValueError,RecursionError):
        print('{"status":"invalid_or_local_error"}')
        sys.exit(1)
