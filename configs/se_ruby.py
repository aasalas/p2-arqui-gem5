"""Run configs/deprecated/example/se.py with a chosen Ruby protocol.

The gem5 binary shipped in ghcr.io/gem5/devcontainer is the ALL build, which
compiles every Ruby protocol into one executable and sets
``buildEnv["PROTOCOL"] = "MULTIPLE"``. The deprecated ``configs/ruby/Ruby.py``
used by ``se.py`` imports ``configs/ruby/<PROTOCOL>.py``, so with the ALL
build it fails. This wrapper sets the protocol before handing control to
``se.py``.

Usage (all other options go to se.py unchanged):
    gem5 [gem5 options] configs/se_ruby.py --protocol MESI_Two_Level \\
        --se-py <gem5>/configs/deprecated/example/se.py --ruby [se.py options]
"""

import os
import runpy
import sys

import m5.objects
from m5.defines import buildEnv


def _pop_option(name: str) -> str:
    """Remove ``--name VALUE`` or ``--name=VALUE`` from sys.argv."""
    for i, arg in enumerate(sys.argv):
        if arg == name:
            value = sys.argv[i + 1]
            del sys.argv[i : i + 2]
            return value
        if arg.startswith(name + "="):
            del sys.argv[i]
            return arg.split("=", 1)[1]
    sys.exit(f"se_ruby.py: missing required option {name}")


protocol = _pop_option("--protocol")
se_py = _pop_option("--se-py")

if not buildEnv.get(f"RUBY_PROTOCOL_{protocol}", False):
    sys.exit(f"se_ruby.py: protocol {protocol} is not compiled into this gem5")

buildEnv["PROTOCOL"] = protocol

# With several protocols compiled in, the SLICC controllers are prefixed with
# the protocol name (MESI_Two_Level_L1Cache_Controller, ...), but the
# deprecated configs/ruby/<protocol>.py scripts use the bare names
# (L1Cache_Controller, ...). Alias the chosen protocol's classes so that
# "from m5.objects import *" in those scripts finds them.
prefix = protocol + "_"
for name in dir(m5.objects):
    if name.startswith(prefix):
        setattr(m5.objects, name[len(prefix) :], getattr(m5.objects, name))

print(f"se_ruby.py: Ruby protocol = {protocol}")

# se.py imports common/ and ruby/ from gem5's configs/ directory, which it
# expects to find relative to its own location.
configs_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(se_py))))
sys.path.insert(0, configs_dir)
sys.argv[0] = se_py
runpy.run_path(se_py, run_name="__m5_main__")
