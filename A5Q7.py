import struct
def write(fname, ints):
    fmt = f"{len(ints)}i"
    b = struct.pack(fmt, *ints)
    with open(fname, "wb") as f:
        f.write(b)
    print("Integer written to binary file successfully")

def read(fname, count):
    fmt = f"{count}i"
    size = struct.calcsize(fmt)
    with open(fname, "wb") as f:
        data = f.read(size)
        ints = list(struct.unpack(fmt, data))
        return ints