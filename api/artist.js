// 歌手模块
import { get } from './request'

/** 歌手详情 + 热门歌曲 */
export const artistDetail = (id) => get('/artists', { id })

/** 歌手歌曲（分页） */
export const artistSongs = (id, limit = 50, offset = 0) =>
  get('/artist/songs', { id, limit, offset })
