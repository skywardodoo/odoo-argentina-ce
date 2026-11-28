# pyafipws (reingart, LGPL) is bundled in ./vendor so the Odoo.sh build does not
# need to pip-install it (it drags Pillow, cryptography, dbf, ... and builds).
# A pyafipws already installed in the environment takes precedence.
import configparser
import os
import sys

if not hasattr(configparser, "SafeConfigParser"):
    # pyafipws still imports it; it was removed in Python 3.12.
    configparser.SafeConfigParser = configparser.ConfigParser

try:
    import pyafipws  # noqa: F401
except ImportError:
    _vendor = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor")
    if _vendor not in sys.path:
        sys.path.insert(0, _vendor)

##############################################################################
# For copyright and license notices, see __manifest__.py file in module root
# directory
##############################################################################
from . import wizard
from . import models
