import asyncio
import sys
import os
sys.path.insert(1, os.path.join(sys.path[0], '..'))  


from queries.core import create_metadata, insert_data
from queries.orm import create_tables, insert_workers

# create_metadata()
# insert_data()
create_tables()
asyncio.run(insert_workers())