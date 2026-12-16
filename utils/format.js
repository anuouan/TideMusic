// 通用格式化工具

/** 播放量：12000 -> 1.2万 */
export const formatCount = (n) => {
  if (!n || n < 0) return '0'
  if (n >= 100000000) return (n / 100000000).toFixed(1) + '亿'
  if (n >= 10000) return (n / 10000).toFixed(1) + '万'
  return String(n)
}

/** 秒数 -> mm:ss */
export const formatDuration = (seconds) => {
  const s = Math.max(0, Math.floor(seconds || 0))
  const m = Math.floor(s / 60)
  const r = s % 60
  return `${m}:${String(r).padStart(2, '0')}`
}

/** 毫秒时长 -> mm:ss */
export const formatMs = (ms) => formatDuration((ms || 0) / 1000)

/** 歌手数组 -> "A / B" */
export const artistsText = (song) => {
  if (!song) return ''
  const list = song.ar || song.artists || []
  return list.map((a) => a.name).filter(Boolean).join(' / ')
}
