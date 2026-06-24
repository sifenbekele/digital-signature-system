import sys
from src.keygen import generate_keys
from src.signer import sign_file
from src.verifier import verify_signature


def print_help():
    print("""
Commands:
  generate-keys
  sign <file_path>
  verify <file_path> <signature_path>
""")


def main():
    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1]

    if command == "generate-keys":
        generate_keys()

    elif command == "sign":
        if len(sys.argv) != 3:
            print("Usage: sign <file_path>")
            return
        sign_file(sys.argv[2])

    elif command == "verify":
        if len(sys.argv) != 4:
            print("Usage: verify <file_path> <signature_path>")
            return
        verify_signature(sys.argv[2], sys.argv[3])

    else:
        print("Unknown command")
        print_help()


if __name__ == "__main__":
    main()