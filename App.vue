<script>
export default {
  onLaunch() {
    console.log('[TideMusic] launch')
  },
  onShow() {
    console.log('[TideMusic] show')
  },
  onHide() {
    console.log('[TideMusic] hide')
  }
}
</script>

<style>
/* 汽水音乐官方 iconfont（从 APK 提取，static/fonts/iconfont.ttf） */
@font-face {
  font-family: 'LunaIcon';
  src: url('/static/fonts/iconfont.ttf') format('truetype');
  font-weight: normal;
  font-style: normal;
  font-display: block;
}

.ico {
  font-family: 'LunaIcon', sans-serif;
  font-style: normal;
  font-weight: normal;
  line-height: 1;
  display: inline-block;
  -webkit-font-smoothing: antialiased;
}

/* 全局样式 */
page {
  background-color: #121212;
  color: #ffffff;
  font-family: -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Helvetica Neue', sans-serif;
}

view,
text {
  box-sizing: border-box;
}
</style>
