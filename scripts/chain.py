"""Read Bittensor's chain directly: no key, no account, nothing to sign.

Used by check_chain.py. It talks to a public node over HTTPS (JSON-RPC) and
reads the chain's own description of its data (the metadata), so a value is
decoded the way the chain defines it, and a value nobody has set is read as
the chain's default, not as "missing".

    from chain import Chain
    chain = Chain()                       # the latest block
    chain.storage("SubtensorModule", "SubnetLimit")
    chain.constant("SubtensorModule", "KeySwapCost")
    chain.per_subnet("SubtensorModule", "Tempo")   # {netuid: value}
"""
import hashlib
import json
import os
import time
import urllib.request

import xxhash
from scalecodec.base import RuntimeConfigurationObject, ScaleBytes
from scalecodec.type_registry import load_type_registry_preset

NODE = os.environ.get("BITTENSOR_NODE", "https://entrypoint-finney.opentensor.ai")
AGENT = "bittensor-book-checks/1.0 (+https://github.com/taogalaxy-open/bittensor-a-to-z)"


def twox(data: bytes, bits: int) -> bytes:
    return b"".join(xxhash.xxh64(data, seed=i).digest()[::-1] for i in range(bits // 64))


HASHERS = {
    "Identity": lambda b: b,
    "Twox64Concat": lambda b: twox(b, 64) + b,
    "Twox128": lambda b: twox(b, 128),
    "Twox256": lambda b: twox(b, 256),
    "Blake2_128": lambda b: hashlib.blake2b(b, digest_size=16).digest(),
    "Blake2_128Concat": lambda b: hashlib.blake2b(b, digest_size=16).digest() + b,
    "Blake2_256": lambda b: hashlib.blake2b(b, digest_size=32).digest(),
}


def as_scale(value) -> ScaleBytes:
    """Defaults and constants come either as hex or as text the library already decoded."""
    if isinstance(value, str):
        return ScaleBytes(value if value.startswith("0x") else "0x" + value.encode("utf-8").hex())
    return ScaleBytes(bytes(value))


class ChainError(Exception):
    pass


class Missing(ChainError):
    """The item is not in this version of the chain's software: renamed or removed by an upgrade."""


class Chain:
    def __init__(self, node: str = NODE, block: int | None = None):
        self.node, self.attempts, self._netuids = node, 4, None
        # The last finalized block, which every server behind a public address already has.
        head = self.rpc("chain_getFinalizedHead") if block is None else self.rpc("chain_getBlockHash", [block])
        self.block, self.hash = int(self.rpc("chain_getHeader", [head])["number"], 16), head
        self.runtime = self.rpc("state_getRuntimeVersion", [self.hash])["specVersion"]
        self.types = RuntimeConfigurationObject()
        self.types.update_type_registry(load_type_registry_preset("core"))
        self.metadata = self.types.create_scale_object(
            "MetadataVersioned", data=ScaleBytes(self.rpc("state_getMetadata", [self.hash])))
        self.metadata.decode()
        self.types.add_portable_registry(self.metadata)
        self.timestamp = self.storage("Timestamp", "Now")  # milliseconds

    def rpc(self, method: str, params: list | None = None):
        body = json.dumps({"id": 1, "jsonrpc": "2.0", "method": method, "params": params or []}).encode()
        request = urllib.request.Request(self.node, data=body,
                                         headers={"Content-Type": "application/json", "User-Agent": AGENT})
        last = None
        # A public address spreads requests over several servers, and one of them may be
        # down, or may not keep the state asked for: ask again, then give up.
        for attempt in range(self.attempts):
            if attempt:
                time.sleep(3 * attempt)
            try:
                with urllib.request.urlopen(request, timeout=30) as response:
                    reply = json.load(response)
                if "error" not in reply:
                    return reply["result"]
                last = reply["error"]
            except Exception as error:
                last = error
        self.attempts = 2  # the node is struggling: fail sooner on the next reads
        raise ChainError(f"{method}: the node did not answer ({last})")

    def _entry(self, pallet: str, item: str):
        try:
            entry = self.metadata.get_metadata_pallet(pallet).get_storage_function(item)
        except Exception:
            entry = None
        if entry is None:
            raise Missing(f"{pallet}.{item} does not exist in runtime {self.runtime}")
        return entry

    def _decode(self, type_string: str, raw):
        return self.types.create_scale_object(type_string, data=as_scale(raw)).decode()

    def _prefix(self, pallet: str, item: str) -> bytes:
        return twox(pallet.encode(), 128) + twox(item.encode(), 128)

    def storage(self, pallet: str, item: str, *keys):
        entry = self._entry(pallet, item)
        if len(keys) != len(entry.get_params_type_string()):
            raise ChainError(f"{pallet}.{item} takes {len(entry.get_params_type_string())} keys, not {len(keys)}: "
                             f"for a value per subnet, use count or values")
        key = self._prefix(pallet, item)
        for type_string, hasher, value in zip(entry.get_params_type_string(), entry.get_param_hashers(), keys):
            key += HASHERS[hasher](bytes(self.types.create_scale_object(type_string).encode(value).data))
        raw = self.rpc("state_getStorage", ["0x" + key.hex(), self.hash])
        return self._decode(entry.get_value_type_string(), raw if raw is not None else entry.value["default"])

    def constant(self, pallet: str, name: str):
        try:
            found = self.metadata.get_metadata_pallet(pallet).constants
        except Exception:
            found = []
        for constant in found:
            if constant.value["name"] == name:
                return self._decode(constant.type, constant.value["value"])
        raise Missing(f"constant {pallet}.{name} does not exist in runtime {self.runtime}")

    def netuids(self) -> list[int]:
        """Every subnet that exists, root (0) included."""
        if self._netuids is None:
            self._netuids = sorted(n for n, added in self._all("SubtensorModule", "NetworksAdded").items() if added)
        return self._netuids

    def per_subnet(self, pallet: str, item: str) -> dict:
        """The value for every existing subnet but root, with the default where none is set."""
        entry = self._entry(pallet, item)
        default = self._decode(entry.get_value_type_string(), entry.value["default"])
        stored = self._all(pallet, item)
        return {netuid: stored.get(netuid, default) for netuid in self.netuids() if netuid != 0}

    def _all(self, pallet: str, item: str) -> dict:
        """Every stored value of a map keyed by one subnet number (u16)."""
        entry = self._entry(pallet, item)
        hasher = entry.get_param_hashers()[0]
        prefix = "0x" + self._prefix(pallet, item).hex()
        keys, start = [], None
        while True:
            page = self.rpc("state_getKeysPaged", [prefix, 1000, start, self.hash])
            keys += page
            if len(page) < 1000:
                break
            start = page[-1]
        skip = {"Identity": 0, "Twox64Concat": 8, "Blake2_128Concat": 16}[hasher]
        values = {}
        for i in range(0, len(keys), 200):
            for key, raw in self.rpc("state_queryStorageAt", [keys[i:i + 200], self.hash])[0]["changes"]:
                netuid = int.from_bytes(bytes.fromhex(key[2 + 64 + 2 * skip:][:4]), "little")
                values[netuid] = self._decode(entry.get_value_type_string(), raw if raw is not None else entry.value["default"])
        return values

    def surface(self) -> dict:
        """What this version of the chain's software offers, to compare one version with the next.

        For each pallet: each stored item with its number of keys and its default, each constant
        with its value (both as raw hex), and the names of its calls. Types are left out: their
        numbers in the metadata change from one version to the next without meaning anything.
        """
        def raw(value) -> str:
            return "0x" + bytes(as_scale(value).data).hex()

        out = {}
        for pallet in self.metadata.pallets:
            out[pallet.name] = {
                "storage": {item.value["name"]: [len(item.get_params_type_string()), raw(item.value["default"])]
                            for item in pallet.storage or [] if not item.value["name"].startswith(":")},
                "constants": {constant.value["name"]: raw(constant.value["value"]) for constant in pallet.constants or []},
                "calls": sorted(call.name for call in pallet.calls or []),
            }
        return out

    def at(self, block: int) -> "Chain":
        """The same reader, at an earlier block. A node keeps 256 blocks of state by default."""
        earlier = Chain.__new__(Chain)
        earlier.__dict__.update(self.__dict__)
        earlier.block, earlier.hash, earlier._netuids = block, self.rpc("chain_getBlockHash", [block]), None
        return earlier

    def issued_per_block(self, window: int = 200) -> float:
        """New TAO per block: the growth of the TAO issued over the last 200 blocks (40 minutes).

        Since 16 December 2026 the TAO the chain removes is burned without lowering the
        issued total (subtensor v508, migrate_tao_removal_accounting), so its growth is the new TAO.
        """
        now = self.storage("SubtensorModule", "TotalIssuance")
        then = self.at(self.block - window).storage("SubtensorModule", "TotalIssuance")
        return (now - then) / 1e9 / window
