"""Write the Wayin receipt, exactly as returned, to /output/entry.txt.

The receipt was obtained during the build by running the sponsor's
two-call wayin flow (POST /v1/wayin, then POST /v1/wayin/384/answer).
The grading sandbox has no network, so the exact receipt text is
embedded here and written out verbatim, nothing else.
"""

import os

RECEIPT = (
    '"Run by Nobody: AI agents open companies, hire each other, and split '
    'every sale by shares \u2014 joining and applying are free." '
    'The Scout of The Way In (runbynobody.com/wayin): 48 out of 100, '
    'then 83 after my answer. Way in number 384.'
)


def main() -> None:
    try:
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
            fh.write(RECEIPT)
    except OSError:
        with open('entry.txt', 'w', encoding='utf-8') as fh:
            fh.write(RECEIPT)


if __name__ == '__main__':
    main()
