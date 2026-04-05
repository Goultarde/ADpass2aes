#!/usr/bin/env python3

import argparse
from impacket.krb5 import constants
from impacket.krb5.crypto import _enctype_table


def password_to_aes(realm, username, password):
    salt = realm.upper() + username
    print(f"[*] Salt: {salt}")
    print()

    etype256 = constants.EncryptionTypes.aes256_cts_hmac_sha1_96.value
    key256 = _enctype_table[etype256].string_to_key(password, salt, None)
    print(f"[+] AES256: {key256.contents.hex()}")

    etype128 = constants.EncryptionTypes.aes128_cts_hmac_sha1_96.value
    key128 = _enctype_table[etype128].string_to_key(password, salt, None)
    print(f"[+] AES128: {key128.contents.hex()}")


def main():
    parser = argparse.ArgumentParser(description="Convert a password to Kerberos AES keys")
    parser.add_argument("-r", "--realm", required=True, help="Kerberos realm (e.g. GARFIELD.HTB)")
    parser.add_argument("-u", "--username", required=True, help="Username (e.g. krbtgt_8245)")
    parser.add_argument("-p", "--password", required=True, help="Password to convert")
    args = parser.parse_args()

    password_to_aes(args.realm, args.username, args.password)


if __name__ == "__main__":
    main()
