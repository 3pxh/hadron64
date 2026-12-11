"""Minimal App Store Connect API client (standard library + /usr/bin/openssl for the ES256 signature).

Credentials, shared with ../hive and ../phonelicker: an App Store Connect API key (Users and Access >
Integrations > App Store Connect API, role App Manager). The .p8 lives at
~/.appstoreconnect/private_keys/AuthKey_<KEY ID>.p8 and the ids in ~/.appstoreconnect/hive.env:
  ASC_KEY_ID=XXXXXXXXXX
  ASC_ISSUER_ID=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
"""
import base64, hashlib, json, os, subprocess, sys, time, urllib.error, urllib.request

APP_ID = "6825687801"  # Hadron 64's App Store Connect record (com.hoqqanen.hadron64)
API = "https://api.appstoreconnect.apple.com"
CONF = os.path.expanduser("~/.appstoreconnect")


def _b64(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def _der_to_raw(sig):
    # ECDSA-Sig-Value ::= SEQUENCE { r INTEGER, s INTEGER } -> 64 bytes r||s
    i = 2 if sig[1] < 0x80 else 2 + (sig[1] & 0x7F)
    out = b""
    for _ in range(2):
        assert sig[i] == 0x02
        n = sig[i + 1]
        out += sig[i + 2: i + 2 + n].lstrip(b"\0").rjust(32, b"\0")
        i += 2 + n
    return out


def _creds():
    env = {}
    try:
        for line in open(os.path.join(CONF, "hive.env")):
            if "=" in line and not line.startswith("#"):
                k, v = line.strip().split("=", 1)
                env[k] = v.strip().strip('"')
    except OSError:
        pass
    key_id = os.environ.get("ASC_KEY_ID") or env.get("ASC_KEY_ID")
    issuer = os.environ.get("ASC_ISSUER_ID") or env.get("ASC_ISSUER_ID")
    key = os.path.join(CONF, "private_keys", f"AuthKey_{key_id}.p8")
    if not key_id or not issuer or not os.path.exists(key):
        sys.exit(f"no App Store Connect API key: see {__file__} for setup")
    return key_id, issuer, key


_token, _exp = None, 0


def _auth():
    global _token, _exp
    now = int(time.time())
    if now > _exp - 60:
        key_id, issuer, key = _creds()
        head = _b64(json.dumps({"alg": "ES256", "kid": key_id, "typ": "JWT"}).encode())
        body = _b64(json.dumps({"iss": issuer, "iat": now, "exp": now + 1200, "aud": "appstoreconnect-v1"}).encode())
        sig = subprocess.run(["/usr/bin/openssl", "dgst", "-sha256", "-sign", key],
                             input=f"{head}.{body}".encode(), capture_output=True, check=True).stdout
        _token, _exp = f"{head}.{body}.{_b64(_der_to_raw(sig))}", now + 1200
    return _token


def _open(req, timeout):
    """urlopen, retrying dropped connections (not HTTP errors) a few times."""
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError:
            raise
        except (urllib.error.URLError, OSError) as e:  # OSError covers socket.timeout on 3.9
            if attempt == 4:
                raise
            print(f"  network error ({e}), retrying")
            time.sleep(3 * (attempt + 1))


def call(method, path, data=None, ok=()):
    """`path` starts with /v1/ or /v2/. Returns parsed JSON, or None for an HTTP code listed in `ok`."""
    r = urllib.request.Request(API + path, method=method,
                               data=json.dumps(data).encode() if data is not None else None,
                               headers={"Authorization": "Bearer " + _auth(), "Content-Type": "application/json"})
    try:
        body = _open(r, 120)
        return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        if e.code in ok:
            return None
        raise SystemExit(f"{method} {path}: HTTP {e.code} {e.read().decode()[:1500]}")


def get(path):
    return call("GET", path, ok=(404,)) or {}


def get_all(path):
    out = []
    while path:
        r = call("GET", path)
        out += r["data"]
        nxt = r.get("links", {}).get("next")
        path = nxt[len(API):] if nxt else None
    return out


def upload_asset(data, operations):
    """Send a file's bytes to the upload operations an asset reservation returned; returns its MD5."""
    for op in operations:
        req = urllib.request.Request(op["url"], data=data[op["offset"]:op["offset"] + op["length"]], method=op["method"])
        for h in op["requestHeaders"]:
            req.add_header(h["name"], h["value"])
        _open(req, 300)
    return hashlib.md5(data).hexdigest()


def editable_version():
    """The iOS App Store version in Prepare for Submission (the one the listing scripts edit)."""
    for v in get_all(f"/v1/apps/{APP_ID}/appStoreVersions?filter[platform]=IOS"):
        if v["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED",
                                                 "METADATA_REJECTED"):
            return v
    sys.exit("No editable iOS version (Prepare for Submission). Create the next version in App Store Connect first.")
