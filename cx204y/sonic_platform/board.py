import struct

CPLD = "/sys/bus/i2c/devices/6-0040/X204Y"
EEPROM_PATH = "/sys/bus/i2c/devices/7-0050/eeprom"
PORTS_PARAM_PATH = "/sys/module/x204y_cpld/parameters/ports"


def _ports_from_eeprom(path=EEPROM_PATH):
    try:
        with open(path, "rb") as fd:
            hdr = fd.read(11)
            if len(hdr) < 11 or hdr[:8] != b"TlvInfo\x00" or hdr[8] != 1:
                return None
            total_len = struct.unpack(">H", hdr[9:11])[0]
            if total_len > 2048:
                return None
            body = fd.read(total_len)
    except OSError:
        return None
    pos = 0
    end = len(body)
    vals = {}
    while pos + 2 <= end:
        code, length = body[pos], body[pos + 1]
        pos += 2
        if pos + length > end:
            break
        if code in (0x21, 0x28):
            vals[code] = body[pos:pos + length].decode("ascii", "ignore").lower()
        pos += length
        if code == 0xFE:
            break
    for code in (0x21, 0x28):
        val = vals.get(code, "")
        if "24gt" in val:
            return 24
        if "48gt" in val:
            return 48
    return None


def detect_copper_ports():
    try:
        with open(PORTS_PARAM_PATH, "r") as fd:
            val = int(fd.read().strip())
        if val in (24, 48):
            return val
    except (OSError, ValueError):
        pass
    ports = _ports_from_eeprom()
    if ports is not None:
        return ports
    raise RuntimeError("Cannot determine CX204Y port count from x204y-cpld or EEPROM")
