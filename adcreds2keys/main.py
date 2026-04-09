#!/usr/bin/env python3

import argparse
from impacket.ntlm import compute_nthash
from impacket.krb5 import constants
from impacket.krb5.crypto import _enctype_table


def password_to_aes(realm, username, password):
    domain = realm.upper()
    salt = domain + username

    print(f"[*] Input password             : {password}")
    print(f"[*] Input username             : {username}")
    print(f"[*] Input domain               : {domain}")
    print(f"[*] Salt                       : {salt}")

    rc4 = compute_nthash(password).hex().upper()

    etype128 = constants.EncryptionTypes.aes128_cts_hmac_sha1_96.value
    key128 = _enctype_table[etype128].string_to_key(password, salt, None)

    etype256 = constants.EncryptionTypes.aes256_cts_hmac_sha1_96.value
    key256 = _enctype_table[etype256].string_to_key(password, salt, None)

    etype_des = constants.EncryptionTypes.des_cbc_md5.value
    key_des = _enctype_table[etype_des].string_to_key(password, salt, None)

    print(f"[*]       rc4_hmac             : {rc4}")
    print(f"[*]       aes128_cts_hmac_sha1 : {key128.contents.hex().upper()}")
    print(f"[*]       aes256_cts_hmac_sha1 : {key256.contents.hex().upper()}")
    print(f"[*]       des_cbc_md5          : {key_des.contents.hex().upper()}")


def main():
    parser = argparse.ArgumentParser(description="Convert a password to Kerberos AES keys")
    parser.add_argument("-r", "--realm", required=True, help="Kerberos realm (e.g. GARFIELD.HTB)")
    parser.add_argument("-u", "--username", required=True, help="Username (e.g. krbtgt_8245)")
    parser.add_argument("-p", "--password", required=True, help="Password to convert")
    args = parser.parse_args()

    password_to_aes(args.realm, args.username, args.password)


if __name__ == "__main__":
    main()
