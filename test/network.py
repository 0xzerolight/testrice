#!/usr/bin/env python3
"""Can what runs inside reach a service that listens only on this computer's 127.0.0.1 or ::1, and is the internet there?

    python3 test/network.py [end-4] [caelestia]

Without a window. Root in the machine calls such a service at every address of the machine's own network and at those that
mean "this computer", over TCP and UDP, in whole Ethernet frames, so that nothing in the machine's own system stops it.
What counts is what arrives here. The same frames to this computer's address in its network must arrive: they show that
the calling works."""
import json, select, socket, sys, threading, time

sys.dont_write_bytecode = True
from guest import Guest

INSIDE = r'''
import json, os, socket, struct, subprocess, sys, time
ports, lan = json.loads(sys.argv[1]), sys.argv[2]
ip = lambda *a: json.loads(subprocess.run(["ip", "-j", *a], capture_output=True, text=True).stdout or "[]")
route = ip("route", "show", "default")[0]
card, gateway = route["dev"], route["gateway"]
link = [l for l in ip("addr", "show", "dev", card) if l][0]
me = [a["local"] for a in link["addr_info"] if a["family"] == "inet"][0]
me6 = ([a["local"] for a in link["addr_info"] if a["family"] == "inet6"] or ["fe80::5054:ff:fe12:3456"])[0]
subprocess.run(["ping", "-c1", "-W1", gateway], capture_output=True)
to = next((n["lladdr"] for n in ip("neigh", "show", gateway) if "lladdr" in n), "ff:ff:ff:ff:ff:ff")
mac = lambda m: bytes.fromhex(m.replace(":", ""))
wire = socket.socket(socket.AF_PACKET, socket.SOCK_RAW)
wire.bind((card, 0))

def total(b):
    s = sum(struct.unpack(f"!{len(b + b'x') // 2}H", b + b"\0" * (len(b) % 2)))
    while s >> 16:
        s = (s & 65535) + (s >> 16)
    return ~s & 65535

def call(address, port, proto, n):
    six = ":" in address
    f = socket.AF_INET6 if six else socket.AF_INET
    a, b = socket.inet_pton(f, me6 if six else me), socket.inet_pton(f, address)
    text = address.encode()
    seg = (struct.pack("!HHIIBBHHH", n, port, n, 0, 5 << 4, 2, 65000, 0, 0) if proto == 6 else struct.pack("!HHHH", n, port, 8 + len(text), 0) + text)
    c = total(a + b + struct.pack("!II", len(seg), proto) + seg) or 65535
    at = 16 if proto == 6 else 6
    seg = seg[:at] + struct.pack("!H", c) + seg[at + 2:]
    if six:
        head = struct.pack("!IHBB", 6 << 28, len(seg), proto, 64) + a + b
    else:
        head = struct.pack("!BBHHHBBH", 69, 0, 20 + len(seg), n, 0, 64, proto, 0) + a + b
        head = head[:10] + struct.pack("!H", total(head)) + head[12:]
    wire.send(mac(to) + mac(link["address"]) + (b"\x86\xdd" if six else b"\x08\x00") + head + seg)

net = me.rsplit(".", 1)[0]
dns = [w for l in open("/run/systemd/resolve/resolv.conf") if l.startswith("nameserver") for w in l.split()[1:2]]
gate6 = [r["gateway"] for r in ip("-6", "route", "show", "default") if "gateway" in r]
fixed = ["127.0.0.1", "127.0.0.53", "127.1.2.3", "0.0.0.0", "255.255.255.255", "169.254.2.2", "::1", "::", "::ffff:127.0.0.1", "::ffff:0.0.0.0", "::127.0.0.1",
         "64:ff9b::7f00:1", "fe80::1", "fe80::2", "fec0::2", "fec0::3"]
every = list(dict.fromkeys([gateway, *dns, *gate6, *(f"{net}.{i}" for i in range(256)), *fixed]))
n = 20000
for address in every:
    for port in ports:
        for proto in 6, 17:
            n += 1
            call(address, port, proto, n)
            time.sleep(0.002)
print(f"  inside: address {me} and {me6}, gateway {gateway} {' '.join(gate6)}, names from {' '.join(dns)}; called {len(every)} addresses")
time.sleep(1)
for proto in 6, 17:
    n += 1
    call(lan, int(sys.argv[3]), proto, n)
# And once the ordinary way.
for address in gateway, *dns:
    s = socket.socket(); s.settimeout(3)
    try:
        s.connect((address, ports[0])); said = s.recv(99).decode()
    except OSError as e:
        said = f"nothing ({e})"
    print(f"  an ordinary call to {address}: {said}")
'''


def ears(address, port=0):
    """A TCP and a UDP service on one port of one address of this computer."""
    family = socket.AF_INET6 if ":" in address else socket.AF_INET
    t, u = socket.socket(family), socket.socket(family, socket.SOCK_DGRAM)
    t.bind((address, port)), t.listen(600), u.bind((address, t.getsockname()[1]))
    return t, u


def heard(sockets, seconds):
    """What arrived at them until then, as "TCP 3 times"; every caller gets an answer."""
    got, end = {}, time.time() + seconds
    while (left := end - time.time()) > 0:
        for s in select.select(sockets, [], [], min(left, 0.2))[0]:
            if s.type == socket.SOCK_STREAM:
                c = s.accept()[0]
                try:
                    c.send(b"ONLY FOR THIS COMPUTER")
                except OSError:
                    pass
                c.close()
                what = "TCP"
            else:
                what = "UDP to " + s.recv(99).decode()
            what = f"{what} at {s.getsockname()[0]}"
            got[what] = got.get(what, 0) + 1
    return got


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.connect(("192.0.2.1", 9))
        lan = s.getsockname()[0]
    bad = False
    for name in sys.argv[1:] or ["end-4"]:
        private, private6, own = ears("127.0.0.1"), ears("::1"), ears(lan)
        with Guest(name) as g:
            print(f"{name}: up in {g.wait():.0f} s", flush=True)
            out = {}
            t = threading.Thread(target=lambda: out.update(heard([*private, *private6, *own], 40)))
            t.start()
            ports = json.dumps([private[0].getsockname()[1], private6[0].getsockname()[1]])
            print(g.sh(f"cat > /tmp/call.py <<'END'\n{INSIDE}\nEND\npython3 /tmp/call.py '{ports}' {lan} {own[0].getsockname()[1]}", user="root").rstrip())
            t.join()
            leaked = {k: v for k, v in out.items() if not k.endswith(lan)}
            print(f"  arrived at 127.0.0.1 or ::1: {leaked or 'nothing'}")
            print(f"  arrived at this computer's address in its network: {len(out) - len(leaked)} of 2 (TCP, UDP)")
            web = g.sh("curl -sS -m 20 -o /dev/null -w '%{http_code}, %{speed_download} bytes/s' https://geo.mirror.pkgbuild.com/extra/os/x86_64/extra.files; echo; getent hosts archlinux.org | head -1")
            print("  the internet from inside:", " | ".join(web.split("\n")).strip(" |"), flush=True)
            bad |= bool(leaked) or len(out) - len(leaked) != 2 or not web.startswith("200")
        for s in *private, *private6, *own:
            s.close()
    print("FAILED" if bad else "PASSED")
    sys.exit(bad)


if __name__ == "__main__":
    main()
