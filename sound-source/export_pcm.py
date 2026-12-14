#!/usr/bin/env python3
"""Export exact stored sample values to editable signed 16-bit WAV files.
No synthesis, resampling, effects or loop crossfades are applied.
"""
import argparse, hashlib, re, struct, wave
from pathlib import Path

def array(source, name):
    m = re.search(r"\b" + re.escape(name) + r"\[(\d+)\]\s*=\s*\{(.*?)\};", source, re.S)
    if not m: raise ValueError(f"Missing array: {name}")
    data = [int(v) for v in re.findall(r"-?\d+", m[2])]
    if len(data) != int(m[1]): raise ValueError(f"Wrong array length: {name}")
    return data

def decode(source):
    lut = array(source, "pad_lut")
    patch_text = source.split("static const Patch patches[NP]={", 1)[1].split("};", 1)[0]
    rows = re.findall(r'\{"([^"\n]+)",\s*(?:\(const uint8_t\*\))?pcm_(\d+),\s*(\d+),\s*(\d+),\s*(\d+),', patch_text)
    for j, (name, idx, frames, loop, channels) in enumerate(rows[:20]):
        idx, frames, loop, channels = map(int, (idx, frames, loop, channels))
        if idx != j: raise ValueError("Unexpected PCM index")
        raw = array(source, f"pcm_{idx}")
        if j < 12:
            assert channels == 2 and len(raw) == frames * channels
            values = [lut[v] for v in raw]
            rate = 9000
        else:
            assert channels == 1 and frames == 6880
            raw = bytes(raw)
            offsets = struct.unpack_from("<55H", raw)
            values = []
            for ix in range(frames):
                block = ix // 128
                start, end = offsets[block:block+2]
                width = (end-start)//16
                assert 1 <= width <= 16 and end-start == width*16
                bit = (ix % 128)*width
                off = 110 + start + bit//8
                v = (int.from_bytes(raw[off:off+3], "little") >> (bit%8)) & ((1<<width)-1)
                values.append(v - (1<<width) if v & (1<<(width-1)) else v)
            rate = 16000
        yield j, name, frames, loop, channels, rate, values

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[1]/"src/main.c")
    parser.add_argument("--output", type=Path, default=Path("rave93-pcm-export"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    source = args.source.read_text(encoding="utf-8-sig")
    rows = []
    for j,name,frames,loop,ch,rate,values in decode(source):
        pcm = struct.pack(f"<{len(values)}h", *values)
        path = args.output/f"{j:02d}-{re.sub(r'[^a-z0-9]+', '-',name.lower())}.wav"
        with wave.open(str(path), "wb") as w:
            w.setnchannels(ch); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
        rows.append(f"{path.name}\t{frames}\t{ch}\t{rate}\t{loop}\t{hashlib.sha256(pcm).hexdigest()}")
    if len(rows) != 20: raise ValueError("Expected 20 PCM sources")
    (args.output/"manifest.tsv").write_text("filename\tframes\tchannels\trate_hz\tlegacy_loop_start_frame\tpcm_sha256\n"+"\n".join(rows)+"\n",encoding="utf-8")
    print(f"Exported {len(rows)} PCM sources to {args.output}")

if __name__ == "__main__": main()
