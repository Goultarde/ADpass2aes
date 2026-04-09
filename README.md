# ADcreds2keys

Convert an Active Directory password to Kerberos long-term keys (RC4, AES128, AES256, DES) using impacket's string-to-key derivation.

## Installation

```bash
pipx install git+https://github.com/Goultarde/ADcreds2keys
```

## Usage

```bash
adcreds2keys -r <REALM> -u <USERNAME> -p <PASSWORD>
```

### Arguments

| Flag | Description |
|------|-------------|
| `-r`, `--realm` | Kerberos realm (e.g. `DOMAIN.LOCAL`) |
| `-u`, `--username` | Username (e.g. `administrator`) |
| `-p`, `--password` | Plaintext password |

### Example

```bash
adcreds2keys -r "$DOMAIN" -u "$USER" -p "$PASSWORD"
```

```
[*] Input password             : Password123!
[*] Input username             : administrator
[*] Input domain               : DOMAIN.LOCAL
[*] Salt                       : DOMAIN.LOCALadministrator
[*]       rc4_hmac             : ...
[*]       aes128_cts_hmac_sha1 : ...
[*]       aes256_cts_hmac_sha1 : ...
[*]       des_cbc_md5          : ...
```

## Requirements

- Python 3.8+
- [impacket](https://github.com/fortra/impacket)
