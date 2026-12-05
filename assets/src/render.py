# render.html의 조각을 Edge 헤드리스로 찍어 ../*.png로 저장한다.
# 실행: python render.py   (이 폴더에서, 인터넷 연결 필요: Pretendard 웹폰트)
import os, pathlib, subprocess, tempfile
from PIL import Image

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
here = pathlib.Path(__file__).resolve().parent
out = here.parent
url = here.joinpath("render.html").as_uri()

PIECES = {"banner": (1000, 330), "stack": (1000, 150)}
for k in ["jc", "ol", "nb", "ot", "ch", "pf"]:
    PIECES[k] = (480, 520)

for name, (w, h) in PIECES.items():
    for theme in ["light", "dark"]:
        png = out / f"{name}-{theme}.png"
        prof = tempfile.mkdtemp(prefix="edge-shot-")
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--window-size={w},{h}", "--force-device-scale-factor=2",
                        "--default-background-color=00000000", "--virtual-time-budget=6000",
                        f"--user-data-dir={prof}", f"--screenshot={png}",
                        f"{url}#{name}-{theme}"], check=True, capture_output=True)
        im = Image.open(png)
        im = im.crop((0, 0, w * 2, h * 2))
        im.save(png, optimize=True)
        print(png.name, im.size, png.stat().st_size // 1024, "KB")
