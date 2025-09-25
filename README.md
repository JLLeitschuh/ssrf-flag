# SSRF Flag Server

A simple Python HTTP server designed for testing Server-Side Request Forgery (SSRF) vulnerabilities in open source software.

## Purpose

This tool provides a predictable endpoint that returns a CTF-style flag when accessed, making it useful for:

- Testing SSRF detection and exploitation
- Validating SSRF protection mechanisms
- Security research and vulnerability assessment
- Educational purposes in cybersecurity training

## Usage

```bash
python3 server.py [port]
```

Default port: 8000

## Endpoints

- `GET /flag*` - Returns flag and request headers in JSON format
- Any other endpoint returns 404

## Example Response

```json
{
  "flag": "CTF{ssrf_flag_server_[DATE]}",
  "message": "Congratulations! You found the flag!",
  "request_headers": {
    "Host": "localhost:8000",
    "User-Agent": "curl/7.68.0"
  },
  "request_path": "/flag",
  "request_method": "GET"
}
```

## Security Note

This server is intended for testing purposes only. Do not expose it to untrusted networks or use it in production environments.
