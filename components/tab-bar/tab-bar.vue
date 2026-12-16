<template>
  <view class="tab-bar-wrap">
    <!-- 中央播放键：上浮圆形按钮 -->
    <view class="center-btn" :class="{ loading: player.state.loading }" @click="onCenter">
      <text class="center-icon">{{ player.state.playing ? '❚❚' : '▶' }}</text>
      <view v-if="player.state.playing && player.percent.value > 0" class="ring" :style="{ '--p': player.percent.value + '%' }"></view>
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
          <image class="icon" :src="item.key === current ? item.iconOn : item.iconOff" mode="aspectFit" />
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

const items = [
  { key: 'discovery', label: '发现', iconOff: '/static/tab/discovery.png', iconOn: '/static/tab/discovery-on.png' },
  { key: 'square', label: '广场', iconOff: '/static/tab/square.png', iconOn: '/static/tab/square-on.png' },
  { key: 'playing', center: true },
  { key: 'library', label: '歌单', iconOff: '/static/tab/library.png', iconOn: '/static/tab/library-on.png' },
  { key: 'me', label: '我的', iconOff: '/static/tab/me.png', iconOn: '/static/tab/me-on.png' }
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

.icon {
  width: 46rpx;
  height: 46rpx;
}

.label {
  margin-top: 4rpx;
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
  top: -44rpx;
  transform: translateX(-50%);
  width: 116rpx;
  height: 116rpx;
  border-radius: 50%;
  background: linear-gradient(145deg, #ffffff, #e6e0e8);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.45);
  z-index: 10;
}

.center-btn:active {
  transform: translateX(-50%) scale(0.94);
}

.center-btn.loading .center-icon {
  opacity: 0.5;
}

.center-icon {
  font-size: 40rpx;
  color: #1a1420;
  line-height: 1;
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
  padding-bottom: env(safe-area-inset-bottom);
}
</style>
