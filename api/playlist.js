// 歌单模块
import { get } from './request'

/** 歌单详情 */
export const playlistDetail = (id) => get('/playlist/detail', { id })

/** 歌单全部歌曲（大歌单需分页） */
export const playlistTracks = (id, limit = 500, offset = 0) =>
  get('/playlist/track/all', { id, limit, offset })
