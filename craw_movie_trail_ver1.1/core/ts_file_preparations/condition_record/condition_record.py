import os
from loguru import logger
import json

def condition_record(condition_details):

    store_path = r'E:\python_projects\craw_movie_trail\core\ts_file_preparations\condition_record'
    file_name = 'condition_record.json'
    file_path = os.path.join(store_path, file_name)
    logger.info(file_path)

    if type(condition_details) == dict:
        with open(file_path, 'w') as f:
            f.write(json.dumps(condition_details, indent=2, ensure_ascii=False))

    else:
        logger.error('condition_details is not a dict!')

if __name__ == '__main__':
    condition_record(condition_details={'aaa':'bbb'})