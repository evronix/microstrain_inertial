import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/rodel/microstrain_inertial/install/microstrain_inertial_rqt'
