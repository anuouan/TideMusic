// 歌曲模块
import { get } from './request'

/** 歌曲详情（支持数组） */
export const songDetail = (ids) =>
  get('/song/detail', { ids: Array.isArray(ids) ? ids.join(',') : ids })

/** 播放地址（可能返回 null，表示无版权/需付费） */
export const songUrl = (id, level = 'standard') => get('/song/url', { id, level })

/** 歌词 */
export const lyric = (id) => get('/lyric', { id })
