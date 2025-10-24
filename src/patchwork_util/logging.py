# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



import logging

def setup_logging(level_str):
    if setup_logging._is_setup:
        return
    setup_logging._is_setup = True

    level = logging.getLevelNamesMapping().get(level_str.upper()) if level_str else logging.WARNING
    logging.basicConfig(
        level=level,
        format='[%(asctime)s.%(msecs)03d][%(levelname)s][%(name)s] %(message)s',
        datefmt='%H:%M:%S'
    )
setup_logging._is_setup = False