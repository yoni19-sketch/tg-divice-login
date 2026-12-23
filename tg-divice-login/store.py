import json
import os
import time

from cryptography.fernet import Fernet, InvalidToken

import config


def _key():
    if config.KEY_FILE.exists():
        return config.KEY_FILE.read_bytes().strip()
    key = Fernet.generate_key()
    config.KEY_FILE.write_bytes(key)
    os.chmod(config.KEY_FILE, 0o600)
    return key


_fernet = Fernet(_key())


def save(record):
    record = dict(record, saved_at=time.strftime("%Y-%m-%d %H:%M:%S"))
    token = _fernet.encrypt(json.dumps(record).encode()).decode()
    with open(config.SESSION_FILE, "a", encoding="utf-8") as f:
        f.write(token + "\n")
    return record


def load_all():
    if not config.SESSION_FILE.exists():
        return []
    out = []
    for line in config.SESSION_FILE.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            out.append(json.loads(_fernet.decrypt(line.encode())))
        except InvalidToken:
            continue
    return out


def find(phone):
    for r in load_all():
        if r["phone"] == phone:
            return r
    return None