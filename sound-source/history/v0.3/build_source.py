from pathlib import Path
p=Path(__file__).parent
(p/'src/main.c').write_text((p/'engine.c.txt').read_text().replace('/* PCM BANK HERE */',(p/'pcm.inc').read_text()))
