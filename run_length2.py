#!/usr/bin/env python3
"""Run-length encoding for binary/byte data — zero deps."""
def rle_encode_bytes(data):
    if not data:return b''
    out=bytearray();i=0
    while i<len(data):
        val=data[i];count=1
        while i+count<len(data) and data[i+count]==val and count<255:count+=1
        out.append(count);out.append(val);i+=count
    return bytes(out)
def rle_decode_bytes(data):
    out=bytearray()
    for i in range(0,len(data),2):
        out.extend([data[i+1]]*data[i])
    return bytes(out)
def test():
    d=b'\x00\x00\x00\xFF\xFF\x42'
    enc=rle_encode_bytes(d);dec=rle_decode_bytes(enc)
    assert dec==d
    assert len(enc)<len(d)*2
    rep=bytes([0xAA]*200)
    enc2=rle_encode_bytes(rep)
    assert len(enc2)==2  # 200, 0xAA
    print(f"Compressed {len(d)}→{len(enc)} bytes");print("All tests passed!")
if __name__=="__main__":test()
