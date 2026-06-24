from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidSignature


def verify_signature(file_path, signature_path):
    """
    CLI version: reads files from disk
    Returns: True/False and prints result
    """

    with open("keys/public.pem", "rb") as key_file:
        public_key = serialization.load_pem_public_key(
            key_file.read()
        )

    with open(file_path, "rb") as file:
        data = file.read()

    with open(signature_path, "rb") as sig_file:
        signature = sig_file.read()

    try:
        public_key.verify(
            signature,
            data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        print("✓ Signature is VALID")
        return True

    except InvalidSignature:
        print("✗ Signature is INVALID")
        return False


def verify_data(data, signature):
    """
    Web version: works with raw bytes (Streamlit upload)
    Returns: True/False
    """

    with open("keys/public.pem", "rb") as key_file:
        public_key = serialization.load_pem_public_key(
            key_file.read()
        )

    try:
        public_key.verify(
            signature,
            data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True

    except InvalidSignature:
        return False


if __name__ == "__main__":
    verify_signature(
        "files/message.txt",
        "signatures/message.txt.sig"
    )