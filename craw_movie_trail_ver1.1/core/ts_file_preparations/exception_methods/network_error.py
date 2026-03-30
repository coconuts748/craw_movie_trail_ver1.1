import json
import requests
from core.ts_file_preparations.tidy_up_ts_files import tidy_up_ts_files
from loguru import logger

def network_error():

    load_condition_path = r'E:\python_projects\craw_movie_trail\core\ts_file_preparations\condition_record\condition_record.json'
    recheck_object = tidy_up_ts_files()

    with open(load_condition_path,'r') as read_object:
        load_condition = json.load(read_object)
        for key, value in load_condition.items():
            if 'error' in value:
                stop_object_url = key

                request_data = {
                    'referer': 'https://vip.dyttzyplay.com/',
                    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'
                }
                request_url_part = 'https://vip.dytt-network.com/20260218/19961_b6e58b6a/3000k/hls/'
                for y,y_num in zip(recheck_object,range(0,len(recheck_object))):
                    if stop_object_url == y :
                        logger.info(y_num)

                        for t in recheck_object[ y_num : ]:
                            wrong_request_url = request_url_part + recheck_object[t]
                            store_path = r'E:\python_projects\craw_movie_trail\core\ts_file_download\num_{}.ts'.format(
                                y_num)
                            try:
                                r = requests.get(wrong_request_url, headers=request_data)
                                with open(store_path, 'wb') as f:
                                    f.write(r.content)
                            except Exception as a:
                                logger.error(a)
                        break


if __name__ == '__main__':
    # aa = {
    #     'aa' : 'ok',
    #     'bb' : 'ok',
    #     'cc' : 'wrong',
    # }
    #
    # for key_, value_ in aa.items():
    #     print(key_, value_)
    #     if 'wrong' in value_:
    #         logger.error(key_)
    network_error()