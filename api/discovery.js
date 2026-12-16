// 发现模块
import { get } from './request'

/** 推荐歌单（免登录） */
export const personalized = (limit = 20) => get('/personalized', { limit }, { cache: true })

/** 排行榜 */
export const toplist = () => get('/toplist', {}, { cache: true })
