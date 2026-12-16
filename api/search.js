// 搜索模块
import { get } from './request'

// type: 1 单曲 / 10 专辑 / 100 歌手 / 1000 歌单 / 1002 用户
export const search = (keywords, type = 1, limit = 30, offset = 0) =>
  get('/search', { keywords, type, limit, offset })

/** 搜索建议 */
export const searchSuggest = (keywords) => get('/search/suggest', { keywords })

/** 热搜榜 */
export const hotSearch = () => get('/search/hot/detail', {}, { cache: true })
