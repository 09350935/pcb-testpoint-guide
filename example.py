import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def pad(number, net, x, y, ref="R1"):
    rect = {"outline": [[x-2,y-1.6],[x+2,y-1.6],[x+2,y+1.6],[x-2,y+1.6]]}
    return {"id": f"{ref}.{number}", "ref": ref, "pad": number, "net": net,
            "center_mm": [x,y], "copper": [rect], "opening": [rect], "drill": []}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(mode, directory):
    directory = directory / mode
    directory.mkdir(parents=True, exist_ok=True)
    board, source, geometry, spec, output = (directory / name for name in
        ("board.json", "board.png", "geometry.json", "marks.json", "annotated.png"))
    pads = [pad("1","SENSE_P",31,18), pad("2","SENSE_N",21,18), pad("1","GND",12,25,"TP1")]
    view = {"side":"top","mirrored":False}
    write_json(board, {"design":"synthetic-test-board","pads":pads})
    im = Image.new("RGB", (640,400), "#0e3941")
    draw = ImageDraw.Draw(im)
    draw.rounded_rectangle((20,20,620,380), 16, outline="#63b0ad", width=2)
    for x,y in [(4,4),(60,4),(4,36),(60,36)]:
        draw.ellipse((x*10-6,y*10-6,x*10+6,y*10+6),outline="#8eafbf",width=3)
    for item in pads:
        x,y=item["center_mm"]
        draw.rectangle(((x-2)*10,(y-1.6)*10,(x+2)*10,(y+1.6)*10), fill="#deb478")
        draw.text((x*10-10,y*10+23),f'{item["ref"]}-{item["pad"]}',fill="white")
    im.save(source)
    write_json(geometry, {"version":1,"board_sha256":digest(board),"side":"top","pads":pads})
    capture = {"board_sha256":digest(board),"image_sha256":digest(source),"view":view,
               "anchors":[{"board_mm":[x,y],"image_px":[x*10,y*10]} for x,y in [(4,4),(60,4),(4,36),(60,36)]]}
    marks = [{"target":{"ref":p["ref"],"pad":p["pad"],"net":p["net"]},
              "tail":tail,"note":note,"color":colour}
             for p,tail,note,colour in zip(pads,[[424,97],[180,327],[344,310]],
                                          ["RED","BLACK","BLACK"],["#b92941","#14202b","#14202b"])]
    expected = ""
    if mode == "ground":
        marks = [marks[0], marks[2]]
    else:
        marks = marks[:2]
    if mode == "wrong-net":
        marks[0]["target"]["net"] = "GND"
        expected = "expected net 'GND', board has 'SENSE_P'"
    write_json(spec, {"view":view,"capture":capture,"marks":marks,"font_size":19})
    output.unlink(missing_ok=True)
    entry = Path(__file__).resolve().parent / "scripts" / "annotate.py"
    args = [sys.executable,str(entry),str(source),str(spec),str(output),"--board",str(board),"--geometry",str(geometry)]
    result = subprocess.run(args,capture_output=True,text=True)
    if expected:
        if result.returncode == 0 or expected not in result.stderr or output.exists():
            raise RuntimeError(result.stderr or "Expected the mismatched network to be rejected")
        print(f"PASS {mode}: {expected}")
    else:
        result.check_returncode()
        with Image.open(output) as annotated:
            annotated.verify()
        print(f"PASS {mode}: {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("case", choices=["all","ground","differential","wrong-net"])
    parser.add_argument("--output", type=Path, default=Path("results"))
    args = parser.parse_args()
    for case in ["ground","differential","wrong-net"] if args.case == "all" else [args.case]:
        run(case, args.output)


