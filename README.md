# ADpass2aes

Convert an Active Directory password to AES128/AES256 Kerberos keys using impacket's string-to-key derivation.

## Installation

```bash
pipx install https://github.com/Goultarde/ADpass2aes
```

## Usage

```bash
adpass2aes -r <REALM> -u <USERNAME> -p <PASSWORD>
```

### Arguments

| Flag | Description |
|------|-------------|
| `-r`, `--realm` | Kerberos realm (e.g. `DOMAIN.LOCAL`) |
| `-u`, `--username` | Username (e.g. `administrator`) |
| `-p`, `--password` | Plaintext password |

### Example

```bash
adpass2aes -r DOMAIN.LOCAL -u administrator -p 'P@ssw0rd!'
```

```
[*] Salt: DOMAIN.LOCALadministrator

[+] AES256: 3b5f6e...
[+] AES128: 9a2c1d...
```

## Requirements

- Python 3.8+
- [impacket](https://github.com/fortra/impacket)
