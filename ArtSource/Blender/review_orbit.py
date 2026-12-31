from pathlib import Path
D=Path(__file__).resolve().parent
(D.parent/'Previews'/'GrassFinal').mkdir(exist_ok=True)
exec((D/'panorama_natural_v4.py').read_text(encoding='utf-8-sig').replace('NaturalLightV4','GrassFinal'))
