"""Network discovery: find devices on subnets and read name/vendor/model/serial/version via SNMP."""
from __future__ import annotations

import asyncio
import sys
from typing import Any

from .engine import DiscoveryConfig, DiscoveryError, DiscoveryResult, Discoverer
from .snmp import MockSnmpClient, PysnmpClient, SnmpCredentials, SnmpError

__all__ = ["DiscoveryConfig", "DiscoveryError", "DiscoveryResult", "SnmpCredentials", "SnmpError",
           "run_discovery"]


def run_discovery(cfg: DiscoveryConfig, creds: SnmpCredentials, mock: bool = False,
                  client: Any = None) -> DiscoveryResult:
    async def main() -> DiscoveryResult:
        snmp = client or (MockSnmpClient(creds) if mock else PysnmpClient(creds))
        try:
            return await Discoverer(snmp, cfg, mock=mock or isinstance(snmp, MockSnmpClient)).run()
        finally:
            snmp.close()

    if sys.platform == "win32":
        # Sweeping closed ports makes Windows report "connection reset" on the UDP socket; the default
        # (Proactor) loop of some Python versions then stops reading. The selector loop keeps going.
        with asyncio.Runner(loop_factory=asyncio.SelectorEventLoop) as runner:
            return runner.run(main())
    return asyncio.run(main())
