// 音乐库 store：历史播放 / 我喜欢的
// 数据持久化在本地存储，不依赖后端
import { reactive, watch } from 'vue'

const HISTORY_KEY = 'tm:history'
const LIKED_KEY = 'tm:liked'
const MAX_HISTORY = 100

const read = (key, fallback) => {
  try {
    return uni.getStorageSync(key) || fallback
  } catch (e) {
    return fallback
  }
}

const state = reactive({
  history: read(HISTORY_KEY, []),
  liked: read(LIKED_KEY, [])
})

// 自动持久化
watch(
  () => state.history,
  (v) => uni.setStorageSync(HISTORY_KEY, v),
  { deep: true }
)
watch(
  () => state.liked,
  (v) => uni.setStorageSync(LIKED_KEY, v),
  { deep: true }
)

const slim = (song) => ({
  id: song.id,
  name: song.name,
  ar: song.ar || song.artists || [],
  al: song.al || song.album || {},
  dt: song.dt || 0
})

/** 记录播放历史（去重后置顶） */
export const addHistory = (song) => {
  if (!song) return
  const item = { ...slim(song), playedAt: Date.now() }
  state.history = [item, ...state.history.filter((s) => s.id !== song.id)].slice(0, MAX_HISTORY)
}

export const clearHistory = () => {
  state.history = []
}

export const isLiked = (id) => state.liked.some((s) => s.id === id)

export const toggleLike = (song) => {
  if (!song) return
  if (isLiked(song.id)) {
    state.liked = state.liked.filter((s) => s.id !== song.id)
    return false
  }
  state.liked = [slim(song), ...state.liked]
  return true
}

export const useLibraryStore = () => ({
  state,
  addHistory,
  clearHistory,
  isLiked,
  toggleLike
})

export default useLibraryStore
