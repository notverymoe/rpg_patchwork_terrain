#!/usr/bin/env python
# // Copyright 2025 Natalie Baker // Apache v2 // #

# Setup Path
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(os.path.realpath(__file__)), "../src")))

# Run Editor
import re
from cq_editor.__main__ import main

if __name__ == '__main__':
    sys.argv[0] = re.sub(r'(-script\.pyw?|\.exe)?$', '', sys.argv[0])
    sys.exit(main())
