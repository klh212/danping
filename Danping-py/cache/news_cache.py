from typing import List, Dict, Any

from config.cache_conf import set_cache, get_json_cache

NEWS_LIST_PREFIX = "news_list:"

async def set_cache_news_list(category: str, page: int, page_size: int, new_list: List[Dict[str,Any]], expire: int = 1800):
    """
    写入缓存-影视资讯列表
    :param category: 分类
    :param page: 起始页
    :param page_size: 每页数
    :param new_list: 列表数据
    :param expire: 过期时间
    :return:
    """
    key = f"{NEWS_LIST_PREFIX}{category}:{page}:{page_size}"
    return await set_cache(key,new_list,expire)

async def get_cache_new_list(category: str, page: int, page_size: int):
    """
    读取缓存-影视资讯列表
    :param category: 分类
    :param page: 起始页
    :param page_size: 每页数
    :return: 缓存列表数据
    """
    key = f"{NEWS_LIST_PREFIX}{category}:{page}:{page_size}"
    return await get_json_cache(key)