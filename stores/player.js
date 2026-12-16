// 播放器 store（Vue 响应式单例，无需 Pinia）
// 页面通过 usePlayerStore() 拿到同一份状态
import { reactive, computed } from 'vue'
import { audio } from '@/utils/audio'
import { songUrl } from '@/api/song'

const PLAY_MODES = ['order', 'single', 'shuffle']

const state = reactive({
  queue: [],
  index: 0,
  playing: false,
  elapsed: 0,
  duration: 0,
  mode: 'order',
  loading: false,
  ready: false
})

let bound = false

const bindAudio = () => {
  if (bound) return
  bound = true

  audio.on('timeupdate', ({ current, duration }) => {
    state.elapsed = current
    if (duration > 0) state.duration = duration
  })
  audio.on('play', () => (state.playing = true))
  audio.on('pause', () => (state.playing = false))
  audio.on('ended', () => next())
  audio.on('error', () => {
    state.playing = false
    uni.showToast({ title: '该歌曲暂无法播放', icon: 'none' })
  })
}

const current = computed(() => state.queue[state.index] || null)
const percent = computed(() =>
  state.duration ? Math.min(100, (state.elapsed / state.duration) * 100) : 0
)

const loadAndPlay = async () => {
  const song = current.value
  if (!song) return

  bindAudio()
  state.loading = true
  try {
    const res = await songUrl(song.id)
    const url = res?.data?.[0]?.url
    if (!url) {
      state.playing = false
      uni.showToast({ title: '该歌曲暂无版权', icon: 'none' })
      return
    }
    state.elapsed = 0
    state.duration = (song.dt || 0) / 1000
    audio.setSrc(url)
    audio.play()
    state.ready = true
  } catch (e) {
    console.error('[player] load url failed', e)
  } finally {
    state.loading = false
  }
}

/** 设置播放队列并从 index 开始播放 */
export const setQueue = (songs, index = 0) => {
  state.queue = songs || []
  state.index = Math.min(Math.max(0, index), Math.max(0, state.queue.length - 1))
  if (state.queue.length) loadAndPlay()
}

export const playAt = (i) => {
  if (i < 0 || i >= state.queue.length) return
  state.index = i
  loadAndPlay()
}

export const toggle = () => {
  if (!state.queue.length) return
  if (!state.ready) return loadAndPlay()
  state.playing ? audio.pause() : audio.play()
}

export const next = () => {
  if (!state.queue.length) return
  if (state.mode === 'shuffle') {
    state.index = Math.floor(Math.random() * state.queue.length)
  } else {
    state.index = (state.index + 1) % state.queue.length
  }
  loadAndPlay()
}

export const prev = () => {
  if (!state.queue.length) return
  state.index = (state.index - 1 + state.queue.length) % state.queue.length
  loadAndPlay()
}

export const seek = (seconds) => {
  audio.seek(seconds)
  state.elapsed = seconds
}

export const seekPercent = (p) => {
  if (!state.duration) return
  seek((p / 100) * state.duration)
}

export const cycleMode = () => {
  const i = PLAY_MODES.indexOf(state.mode)
  state.mode = PLAY_MODES[(i + 1) % PLAY_MODES.length]
  audio.setLoop(state.mode === 'single')
  const text = { order: '顺序播放', single: '单曲循环', shuffle: '随机播放' }[state.mode]
  uni.showToast({ title: text, icon: 'none' })
}

export const usePlayerStore = () => ({
  state,
  current,
  percent,
  setQueue,
  playAt,
  toggle,
  next,
  prev,
  seek,
  seekPercent,
  cycleMode
})

export default usePlayerStore
