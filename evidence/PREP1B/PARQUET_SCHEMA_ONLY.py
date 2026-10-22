"""Read only Parquet footer schema names/types and row count, using stdlib.
No column data, statistics, key/value metadata or outcome values are decoded.
"""
from pathlib import Path
import json,struct,sys
class Compact:
    def __init__(self,b): self.b=b; self.i=0
    def byte(self):
        n=self.b[self.i]; self.i+=1; return n
    def vint(self):
        x=0; s=0
        while True:
            c=self.byte(); x|=(c&127)<<s
            if not c&128:return x
            s+=7
            if s>70:raise ValueError('varint overflow')
    def integer(self):
        u=self.vint(); return (u>>1)^-(u&1)
    def binary(self,decode=False):
        n=self.vint(); start=self.i; self.i+=n
        return self.b[start:self.i].decode('utf-8') if decode else None
    def field(self,last):
        h=self.byte()
        if h==0:return None
        typ=h&15; d=h>>4
        return (last+d if d else self.integer(),typ)
    def listhead(self):
        h=self.byte(); n=h>>4; return (self.vint() if n==15 else n,h&15)
    def skip(self,t,collection=False):
        if t in (1,2):
            if collection:self.i+=1
        elif t==3:self.i+=1
        elif t in (4,5,6):self.vint()
        elif t==7:self.i+=8
        elif t==8:self.binary()
        elif t in (9,10):
            n,et=self.listhead()
            for _ in range(n):self.skip(et,True)
        elif t==11:
            n=self.vint()
            if n:
                h=self.byte()
                for _ in range(n):self.skip(h>>4,True);self.skip(h&15,True)
        elif t==12:
            last=0
            while (f:=self.field(last)) is not None:
                last,t=f;self.skip(t)
        else:raise ValueError(f'unsupported compact type {t}')
    def schema_element(self):
        out={}; last=0; fields={1:'physical_type',3:'repetition_type',5:'num_children',6:'converted_type'}
        while (f:=self.field(last)) is not None:
            last,t=f
            if last==4 and t==8:out['name']=self.binary(True)
            elif last in fields and t in (4,5,6):out[fields[last]]=self.integer()
            else:self.skip(t)
        return out

def schema_only(path):
    p=Path(path)
    with p.open('rb') as f:
        f.seek(-8,2); length,magic=struct.unpack('<I4s',f.read(8))
        if magic!=b'PAR1':raise ValueError('not Parquet')
        f.seek(-8-length,2); c=Compact(f.read(length))
    out={'source':str(p),'read_scope':'footer schema names/types and num_rows only; no data, statistics or key/value metadata'};last=0
    while (field:=c.field(last)) is not None:
        last,t=field
        if last==2 and t==9:
            n,et=c.listhead()
            if et!=12:raise ValueError('expected schema structs')
            out['schema']=[c.schema_element() for _ in range(n)]
        elif last==3 and t==6:out['num_rows']=c.integer()
        else:c.skip(t)
    return out
if __name__=='__main__':
    print(json.dumps([schema_only(p) for p in sys.argv[1:]],indent=2))
