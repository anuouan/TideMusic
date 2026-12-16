<template>
  <view class="tab-bar-wrap">
    <!-- 中央播放键：上浮圆形按钮 -->
    <view class="center-btn" :class="{ loading: player.state.loading }" @click="onCenter">
      <text class="ico center-icon">{{ player.state.playing ? ICON.pause : ICON.play }}</text>
      <view
        v-if="player.state.playing && player.percent.value > 0"
        class="ring"
        :style="{ '--p': player.percent.value + '%' }"
      ></view>
    </view>

    <view class="tab-bar">
      <view
        v-for="item in items"
        :key="item.key"
        class="tab-item"
        :class="{ center: item.center }"
        @click="onTap(item)"
      >
        <template v-if="!item.center">
          <text class="ico tab-ico" :class="{ on: item.key === current }">{{ item.icon }}</text>
          <text class="label" :class="{ on: item.key === current }">{{ item.label }}</text>
        </template>
      </view>
    </view>

    <view class="safe-bottom"></view>
  </view>
</template>

<script setup>
import { usePlayerStore } from '@/stores/player'

const props = defineProps({
  current: { type: String, default: 'discovery' }
})

const player = usePlayerStore()

// 图标码点来自汽水音乐官方 iconfont（static/fonts/iconfont.ttf）
const cp = (hex) => String.fromCharCode(hex)

const ICON = {
  // 汽水原版：圆形+播放 / 圆形+暂停
  play: cp(0xe68d),
  pause: cp(0xe68c)
}

const items = [
  { key: 'discovery', label: '发现', icon: cp(0xe8b7) },
  { key: 'square', label: '广场', icon: cp(0xe753) },
  { key: 'playing', center: true },
  { key: 'library', label: '歌单', icon: cp(0xe82d) },
  { key: 'me', label: '我的', icon: cp(0xe87d) }
]

const onTap = (item) => {
  if (item.center) return onCenter()
  if (item.key === props.current) return
  uni.reLaunch({ url: `/pages/${item.key}/index` })
}

const onCenter = () => {
  if (props.current === 'playing') return player.toggle()
  uni.reLaunch({ url: '/pages/playing/index' })
}
</script>

<style scoped>
.tab-bar-wrap {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 999;
  background: #16101a;
  border-top: 1rpx solid rgba(255, 255, 255, 0.06);
}

.tab-bar {
  display: flex;
  align-items: center;
  height: 104rpx;
}

.tab-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.tab-item.center {
  pointer-events: none;
}

.tab-ico {
  font-size: 44rpx;
  color: #8a8a8a;
}

.tab-ico.on {
  color: #ffffff;
}

.label {
  margin-top: 6rpx;
  font-size: 20rpx;
  color: #8a8a8a;
  line-height: 1.2;
}

.label.on {
  color: #ffffff;
}

.center-btn {
  position: absolute;
  left: 50%;
  bottom: 0;              /* 贴底：按钮底部与屏幕底部不留空间 */
  transform: translateX(-50%);
  width: 120rpx;
  height: 120rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 10;
}

.center-btn:active {
  transform: translateX(-50%) scale(0.94);
}

.center-btn.loading .center-icon {
  opacity: 0.5;
}

.center-icon {
  font-size: 120rpx;
  color: #ffffff;
}

.ring {
  position: absolute;
  inset: -6rpx;
  border-radius: 50%;
  background: conic-gradient(#e0455a var(--p), transparent 0);
  -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 6rpx), #000 0);
  mask: radial-gradient(farthest-side, transparent calc(100% - 6rpx), #000 0);
}

.safe-bottom {
  /* 按需求取消底部安全区留白，让底栏完全贴底 */
  padding-bottom: 0;
}
</style>
