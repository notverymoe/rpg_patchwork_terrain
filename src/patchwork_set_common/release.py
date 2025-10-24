# // Copyright 2025 Natalie Baker // Apache v2 // #

import patchwork_set_common.base
import patchwork_set_common.extended

# Stub that imports both base and extended to execute them.
# This allows a modest speed improvement for build_release as
# it can reuse the cache.
