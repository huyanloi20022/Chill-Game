from pathlib import Path
D=Path(__file__).resolve().parent
code=(D/'audit_hidden.py').read_text(encoding='utf8-sig' if False else 'utf-8-sig')
code=code.replace("P=D.parent/'Previews'","P=D.parent/'Previews'/'WetlandLayoutV4'").replace('replace("Path(__file__).parent.parent","D.parent")','replace("Path(__file__).parent.parent/\'Previews\'","P")')
code=code.replace("s.cycles.samples=6","s.cycles.samples=8")
exec(code)
