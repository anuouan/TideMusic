// 文本超长横向滚动（跑马灯）
// 用法：const { scrolling, style, measure } = useMarquee('.wrap', '.track', { speed: 40 })
import { ref, computed, nextTick } from 'vue'

export function useMarquee(containerSel, contentSel, options = {}) {
  const speed = options.speed || 40 // 每秒滚动像素
  const gap = options.gap || 40 // 循环间距（px）

  const scrolling = ref(false)
  const dist = ref('0px')
  const dur = ref('0s')

  const style = computed(() => ({ '--dist': dist.value, '--dur': dur.value }))

  const measure = () => {
    nextTick(() => {
      const q = uni.createSelectorQuery()
      q.select(containerSel).boundingClientRect()
      q.select(contentSel).boundingClientRect()
      q.exec((res) => {
        const box = res && res[0]
        const content = res && res[1]
        if (!box || !content) return

        if (content.width > box.width + 1) {
          const total = content.width + gap
          scrolling.value = true
          dist.value = `-${total}px`
          dur.value = `${Math.max(6, Math.round(total / speed))}s`
        } else {
          scrolling.value = false
          dist.value = '0px'
          dur.value = '0s'
        }
      })
    })
  }

  return { scrolling, style, measure }
}

export default useMarquee
