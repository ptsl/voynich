#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os.path
import sys


def main() -> None:
    pass


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(
            "{script}: error: {error}".format(
                script=os.path.basename(sys.argv[0]),
                error=error,
            )
        )
        sys.exit(1)
