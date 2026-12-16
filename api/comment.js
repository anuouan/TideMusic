// 评论模块（只读）
import { get } from './request'

/** 歌曲评论 */
export const commentMusic = (id, limit = 20, offset = 0) =>
  get('/comment/music', { id, limit, offset })
