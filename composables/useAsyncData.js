// 通用异步数据加载：统一 loading / error / 重试
import { ref } from 'vue'

/**
 * @param {Function} loader 返回 Promise 的加载函数
 * @param {Object} opts  { errorText } 失败提示文案
 */
export function useAsyncData(loader, opts = {}) {
  const data = ref(null)
  const loading = ref(false)
  const error = ref('')
  const errorText = opts.errorText || '加载失败，请确认音乐源已启动'

  const load = async (...args) => {
    loading.value = true
    error.value = ''
    try {
      data.value = await loader(...args)
      return data.value
    } catch (e) {
      error.value = errorText
      console.error('[useAsyncData]', e)
      return null
    } finally {
      loading.value = false
    }
  }

  return { data, loading, error, load }
}

export default useAsyncData
