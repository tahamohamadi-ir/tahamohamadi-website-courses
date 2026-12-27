"""Synthetic source-to-BSC pipeline; framing metadata is assumed reliable."""
from itertools import product, combinations
from random import Random
from math import comb

BOOKS = {
    'fixed': dict(zip('ABCD', ('00','01','10','11'))),
    'shannon': dict(zip('ABCD', ('00','01','100','1010'))),
    'huffman': dict(zip('ABCD', ('0','10','111','110'))),
}
DATA = (3,5,6,7)

def encode_source(message, book):
    return ''.join(book[x] for x in message)

def decode_source(bits, book, count):
    reverse = {v:k for k,v in book.items()}
    prefixes = {v[:i] for v in reverse for i in range(len(v))}
    out, word = [], ''
    for bit in bits:
        word += bit
        if word in reverse:
            out.append(reverse[word]); word = ''
        elif word not in prefixes:
            return None
    return ''.join(out) if not word and len(out) == count else None

def syndrome(word):
    s = 0
    for j,b in enumerate(word,1):
        if b == '1': s ^= j
    return s

def h74(data):
    assert len(data) == 4
    w = ['0']*7
    for j,b in zip(DATA,data): w[j-1] = b
    s = syndrome(w)
    for j in (1,2,4): w[j-1] = str(int(bool(s & j)))
    return ''.join(w)

def flip(word, positions):
    w = list(word)
    for j in positions: w[j-1] = '1' if w[j-1]=='0' else '0'
    return ''.join(w)

def dh74(word):
    s = syndrome(word)
    if s: word = flip(word,(s,))
    return ''.join(word[j-1] for j in DATA)

def protect(bits, mode):
    if mode == 'none': return bits, 0, 1, 1
    if mode == 'rep3': return ''.join(b*3 for b in bits), 0, 1, 3
    if mode != 'h74': raise ValueError('unknown mode')
    pad = (-len(bits))%4
    padded = bits+'0'*pad
    return ''.join(h74(padded[i:i+4]) for i in range(0,len(padded),4)), pad, 4, 7

def recover(received, mode, size):
    if mode == 'none': return received
    if mode == 'rep3': return ''.join(str(int(received[i:i+3].count('1')>=2)) for i in range(0,len(received),3))
    if mode == 'h74': return ''.join(dh74(received[i:i+7]) for i in range(0,len(received),7))[:size]
    raise ValueError('unknown mode')

def pipeline(message, book, mode, p, rng):
    if not message or not 0 <= p <= 1: raise ValueError('nonempty message and valid p required')
    payload = encode_source(message,book)
    tx,pad,k,n = protect(payload,mode)
    rx = ''.join(str(int(b)^int(rng.random()<p)) for b in tx)
    full = recover(rx,mode,len(payload)+pad)
    decoded = full[:len(payload)]
    padded = payload+'0'*pad
    return dict(payload=len(payload), tx=len(tx), pad=pad, packed_bytes=(len(tx)+7)//8,
                raw_errors=sum(a!=b for a,b in zip(tx,rx)),
                bit_errors=sum(a!=b for a,b in zip(payload,decoded)),
                blocks=len(tx)//n,
                block_errors=sum(padded[i:i+k]!=full[i:i+k] for i in range(0,len(padded),k)),
                message_error=int(decode_source(decoded,book,len(message))!=message))

def experiment(p, frames=500):
    source = Random(20261209)
    messages = [''.join(source.choices('ABCD',weights=(40,30,20,10),k=40)) for _ in range(frames)]
    for name,book in BOOKS.items():
        for mode in ('none','rep3','h74'):
            rng = Random(20261210)
            rows = [pipeline(m,book,mode,p,rng) for m in messages]
            s = {k:sum(r[k] for r in rows) for k in rows[0]}
            print(f'{p:.2f} {name:7} {mode:4} tx/sym={s["tx"]/(40*frames):.4f} rawBER={s["raw_errors"]/s["tx"]:.5f} postBER={s["bit_errors"]/s["payload"]:.5f} BLER={s["block_errors"]/s["blocks"]:.5f} FER={s["message_error"]/frames:.3f}')

def main():
    words = [''.join(x) for x in product('01',repeat=4)]
    codes = [h74(w) for w in words]
    assert min(sum(a!=b for a,b in zip(x,y)) for x,y in combinations(codes,2)) == 3
    for w,c in zip(words,codes):
        assert syndrome(c)==0 and dh74(c)==w
        for i in range(1,8): assert dh74(flip(c,(i,)))==w
        for ij in combinations(range(1,8),2): assert dh74(flip(c,ij))!=w
        for mask in range(128):
            pos = tuple(j+1 for j in range(7) if mask>>j&1)
            assert (dh74(flip(c,pos))==w) == (len(pos)<=1)
    assert h74('1011')=='0110011' and syndrome(flip('0110011',(5,)))==5
    m='AAAABBBCCD'
    for name,expected in [('fixed',20),('shannon',24),('huffman',19)]:
        book=BOOKS[name]; assert len(encode_source(m,book))==expected
        for mode in ('none','rep3','h74'):
            for msg in (m,'A','D','ABCD'):
                r=pipeline(msg,book,mode,0,Random(1))
                assert r['message_error']==r['bit_errors']==r['block_errors']==0
    for p in (0.02,0.10): experiment(p)
    print('PASS: 120 distances; 112 single flips; 336 double flips; 2048 masks; 36 noiseless pipelines')

if __name__=='__main__': main()
