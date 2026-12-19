
import re
import subprocess

from fastapi import HTTPException


def scan_wifi_interface():
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True,
            encoding="mbcs",
            errors="replace",
            timeout=15,
            check=False,
        )

        if result.returncode != 0:
            raise RuntimeError(result.stderr or "netsh command failed")

        output = result.stdout

        if "There is no wireless interface" in output:
            return {
                "connected": False,
                "message": "No wireless interface detected",
            }

        data = {}

        for line in output.splitlines():
            if ":" not in line:
                continue

            key, value = line.split(":", 1)
            data[key.strip().lower()] = value.strip()

        def get_number(key):
            value = data.get(key, "")
            match = re.search(r"-?\d+(?:\.\d+)?", value)

            if match:
                number = float(match.group())
                return int(number) if number.is_integer() else number

            return None

        state = data.get("state", "").lower()

        return {
            "connected": state == "connected",
            "interface": data.get("name"),
            "adapter": data.get("description"),
            "ssid": data.get("ssid"),
            "bssid": data.get("ap bssid"),
            "band": data.get("band"),
            "channel": get_number("channel"),
            "radio_type": data.get("radio type"),
            "authentication": data.get("authentication"),
            "cipher": data.get("cipher"),
            "signal_percent": get_number("signal"),
            "rssi_dbm": get_number("rssi"),
            "receive_rate_mbps": get_number("receive rate (mbps)"),
            "transmit_rate_mbps": get_number("transmit rate (mbps)"),
        }

    except subprocess.TimeoutExpired:
        raise HTTPException(
            status_code=504,
            detail="Wi-Fi scan timed out",
        )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to read Wi-Fi interface: {error}",
        )

