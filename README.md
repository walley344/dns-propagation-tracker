# DNS Propagation Tracker

A lightweight Python CLI that compares DNS records across Google, Cloudflare, Quad9 and OpenDNS.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python tracker.py example.com
python tracker.py example.com --type MX
python tracker.py nonexistent-test.invalid
python tracker.py --help
```

## Features

- Eight selectable DNS record types
- Per-resolver results and remaining TTL
- Order-independent comparison of returned records
- Missing record, nonexistent domain and DNS error handling
- Consistent, different or inconclusive summary

## Limitations

This is a snapshot, not continuous monitoring. Public resolvers may return different valid answers due to caching, geographic routing or load balancing. Matching responses do not prove global propagation. Direct DNS queries require network access to public resolvers on port 53.
