import sys
import os
sys.path.insert(1, os.path.join(sys.path[0], '..'))  

from queries.core import create_metadata, insert_data


create_metadata()
insert_data()