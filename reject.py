"""Exercise the actual checks on wrong inputs or on wrong test directions."""
import json,subprocess,sys,tempfile
from pathlib import Path
from copy import deepcopy

if not __debug__:
    raise RuntimeError("enable assertions")
src=json.loads(Path("path.json").read_text())
cases=[("mode 4 sign",0,0,-1),("last mass term removed",6,48,0),
       ("diagonal doubled",0,49,2),("constant level removed",0,-1,0)]

with tempfile.TemporaryDirectory() as t:
    def reject(label,script):
        result=subprocess.run([sys.executable,"-B",str(Path(script).resolve())],cwd=t,
                              stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        if result.returncode!=1 or not result.stderr.strip().endswith("AssertionError"):
            raise AssertionError(label)
        reasons=[line.strip() for line in result.stderr.splitlines() if line.strip().startswith("assert ")]
        assert reasons
        print(label,": rejected at",reasons[-1])
    for label,i,j,k in cases:
        path=deepcopy(src)
        path["coefs"][i][j]*=k
        assert path!=src
        Path(t,"path.json").write_text(json.dumps(path))
        reject(label,"square.py")
    Path(t,"path.json").write_text(json.dumps(src))
    for f in ["shape.py","mixed.py","common.py"]:
        Path(t,f).write_bytes(Path(f).read_bytes())
    code=Path("mixed.py").read_text()
    for label,x,y in [("axis reversal","d=R(85)","d=R(-85)"),
                      ("no second correction","z[2+2*i]=F([R(n)/10000])","z[2+2*i]=F(0)")]:
        assert code.count(x)==1
        Path(t,"mixed.py").write_text(code.replace(x,y))
        reject(label,Path(t,"shape.py"))
