from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'audit_natural_v4.py').read_text(encoding='utf-8-sig').replace('NaturalLightV4','GrassFinish'))
