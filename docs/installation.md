# Installation and runtime prerequisites

## Offline pattern

The bundled IP WHOIS/RDAP fixture is normalized using Python's standard library. No ipwhois package, live IP address, or network access is needed:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional ipwhois package

The README lists ipwhois in historical fleet tooling but does not pin a package version. For a live environment, select a tested ipwhois release from the official [ipwhois project](https://github.com/secynic/ipwhois), check its supported Python versions and dependencies, and pin it in a dedicated virtual environment. Do not install an unbounded latest dependency and claim reproducibility.

Live WHOIS/RDAP queries contact external registry services and are subject to rate limits and registry terms. Use only IP addresses within an authorized research purpose; treat ownership and geolocation fields as provider-reported data, not identity proof. The offline fixture makes no live request.

**Status: offline fixture runnable; package version, registry connectivity, and live response behavior remain unverified.**
