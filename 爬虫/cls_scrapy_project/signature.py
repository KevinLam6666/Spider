import hashlib
from typing import Dict, Any


class SignGenerator:
    """Generate CLS sign using SHA1 then MD5 over sorted query string."""

    @staticmethod
    def _stringify(value: Any) -> str:
        if value is None:
            return ""
        if isinstance(value, bool):
            return "true" if value else "false"
        return str(value)

    def compute(self, params: Dict[str, Any]) -> str:
        if not params:
            raise ValueError("params is empty")

        parts = []
        for key in sorted(params.keys()):
            parts.append(f"{key}={self._stringify(params[key])}")
        raw = "&".join(parts)

        sha1_hex = hashlib.sha1(raw.encode("utf-8")).hexdigest()
        md5_hex = hashlib.md5(sha1_hex.encode("utf-8")).hexdigest()
        return md5_hex
