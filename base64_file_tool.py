import argparse, base64, sys
def encode_bytes(data, wrap=76):
    text = base64.b64encode(data).decode()
    if wrap: text = "\n".join(text[i:i+wrap] for i in range(0, len(text), wrap))
    return text
def decode_text(text):
    return base64.b64decode("".join(text.split()))
def main(argv=None):
    p = argparse.ArgumentParser(description="Base64 encode/decode")
    p.add_argument("mode", choices=["encode", "decode"]); p.add_argument("input")
    p.add_argument("-o", "--output"); p.add_argument("--text", action="store_true", help="treat input as literal text")
    a = p.parse_args(argv)
    if a.mode == "encode":
        data = a.input.encode() if a.text else open(a.input, "rb").read()
        out = encode_bytes(data).encode()
    else:
        text = a.input if a.text else open(a.input, encoding="utf-8").read()
        out = decode_text(text)
    if a.output: open(a.output, "wb").write(out)
    else: sys.stdout.buffer.write(out + b"\n")
    return 0
if __name__ == "__main__": raise SystemExit(main())
