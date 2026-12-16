// 音频引擎：统一封装，页面不直接碰 uni API
// 跨端差异（App / 小程序 / H5）全部收敛在这里

let ctx = null
const listeners = new Map()

const ensure = () => {
  if (ctx) return ctx
  ctx = uni.createInnerAudioContext()
  ctx.autoplay = false

  ctx.onTimeUpdate(() => emit('timeupdate', { current: ctx.currentTime || 0, duration: ctx.duration || 0 }))
  ctx.onPlay(() => emit('play'))
  ctx.onPause(() => emit('pause'))
  ctx.onStop(() => emit('stop'))
  ctx.onEnded(() => emit('ended'))
  ctx.onCanplay(() => emit('canplay'))
  ctx.onError((e) => emit('error', e))
  return ctx
}

const emit = (event, payload) => {
  const set = listeners.get(event)
  if (!set) return
  set.forEach((fn) => {
    try {
      fn(payload)
    } catch (e) {
      console.error('[audio] listener error', e)
    }
  })
}

export const audio = {
  on(event, fn) {
    if (!listeners.has(event)) listeners.set(event, new Set())
    listeners.get(event).add(fn)
    return () => listeners.get(event)?.delete(fn)
  },

  setSrc(src) {
    ensure().src = src
  },

  play() {
    ensure().play()
  },

  pause() {
    ensure().pause()
  },

  stop() {
    ensure().stop()
  },

  seek(seconds) {
    ensure().seek(seconds)
  },

  setLoop(loop) {
    ensure().loop = !!loop
  },

  get currentTime() {
    return ctx?.currentTime || 0
  },

  get duration() {
    return ctx?.duration || 0
  },

  destroy() {
    if (!ctx) return
    ctx.stop()
    ctx.destroy()
    ctx = null
    listeners.clear()
  }
}

export default audio
