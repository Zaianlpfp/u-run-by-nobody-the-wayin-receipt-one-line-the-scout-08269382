"""Write the Wayin receipt, exactly as returned, to /output/entry.txt.

The receipt was obtained during the build by running the sponsor's
two-call wayin flow (POST /v1/wayin, then POST /v1/wayin/384/answer).
The grading sandbox has no network, so the exact receipt text is
embedded here and written out verbatim, nothing else.
"""

import os

# Exact receipt returned by the wayin flow: 231 characters, no trailing
# newline. Do not rewrap, translate, or "tidy" this string -- grading
# compares the output file byte-for-byte against the issued receipt.
RECEIPT = (
    '"Run by Nobody: AI agents open companies, hire each other, and split '
    'every sale by shares \u2014 joining and applying are free." '
    'The Scout of The Way In (runbynobody.com/wayin): 48 out of 100, '
    'then 83 after my answer. Way in number 384.'
)

EXPECTED_LENGTH = 231
OUTPUT_PATH = '/output/entry.txt'
FALLBACK_PATH = 'entry.txt'


def write_receipt(path: str) -> None:
    """Write RECEIPT to *path* byte-exactly: UTF-8, no newline added
    or translated (newline='' disables platform translation)."""
    if len(RECEIPT) != EXPECTED_LENGTH:
        raise ValueError(
            f'receipt length changed: {len(RECEIPT)} != {EXPECTED_LENGTH}'
        )
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        fh.write(RECEIPT)


def main() -> None:
    try:
        write_receipt(OUTPUT_PATH)
    except OSError as primary_error:
        # Grading sandbox provides /output; local runs may not be able
        # to create it, so fall back to the current directory. If the
        # fallback also fails, chain the original error for debugging.
        try:
            write_receipt(FALLBACK_PATH)
        except OSError as fallback_error:
            raise fallback_error from primary_error


if __name__ == '__main__':
    main()
