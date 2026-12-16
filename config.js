// 环境配置
// 音乐源：自建 NetEase API
// 启动：start-music-api.bat（HOST=0.0.0.0 PORT=3000）
//
// 真机调试走 USB 反向代理：
//   adb reverse tcp:3000 tcp:3000
//   手机上访问 http://127.0.0.1:3000 即可，不依赖 WiFi

const isDev = process.env.NODE_ENV !== 'production'

// 开发地址：
// - App 真机（USB 反向代理）: http://127.0.0.1:3000
// - H5 / 微信开发者工具（局域网）: http://192.168.5.26:3000
const DEV_API = 'http://127.0.0.1:3000'

// 生产环境：微信小程序真机必须 HTTPS + ICP 备案域名
const PROD_API = 'https://your-domain.com'

export default {
  baseApi: isDev ? DEV_API : PROD_API,
  isDev,
  requestTimeout: 15000
}
