// 专辑模块
import { get } from './request'

/** 专辑详情 */
export const albumDetail = (id) => get('/album', { id })
