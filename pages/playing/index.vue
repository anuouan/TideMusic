<template>
  <view class="page">
    <page-header title="模式选择" :show-back="false">
      <template #right>
        <text class="search" @click="goSearch">🔍</text>
      </template>
    </page-header>

    <view class="cover-wrap">
      <view class="cover" :class="{ paused: !player.state.playing }">
        <text class="cover-text">{{ player.current.value?.name || 'TideMusic' }}</text>
      </view>
    </view>

    <view class="info">
      <text class="song">{{ player.current.value?.name || '暂无播放' }}</text>
      <text class="artist">
        {{ player.current.value ? artistsText(player.current.value) : '从发现页选择一首歌' }}
      </text>
    </view>

    <view class="lyric">
      <text class="line dim">才会毫无保留将一切都给你</text>
      <text class="line active">你真的爱过我吗</text>
      <text class="line dim">晚风微醺</text>
    </view>

    <view class="progress-row">
      <text class="time">{{ formatDuration(player.state.elapsed) }}</text>
      <slider
        class="slider"
        :value="player.percent.value"
        block-size="12"
        activeColor="#ffffff"
        backgroundColor="rgba(255,255,255,0.25)"
        @changing="onChanging"
        @change="onSeek"
      />
      <text class="time">{{ formatDuration(player.state.duration) }}</text>
    </view>

    <view class="controls">
      <text class="mode-btn" @click="player.cycleMode()">{{ modeIcon }}</text>
      <text class="btn" @click="player.prev()">⏮</text>
      <view class="play-btn" @click="player.toggle()">
        <text class="play-icon">{{ player.state.playing ? '❚❚' : '▶' }}</text>
      </view>
      <text class="btn" @click="player.next()">⏭</text>
      <text class="mode-btn" @click="showList">☰</text>
    </view>

    <view class="bottom-space"></view>
    <tab-bar current="playing" />
  </view>
</template>

<script setup>
import { computed } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { usePlayerStore } from '@/stores/player'
import { artistsText, formatDuration } from '@/utils/format'

const player = usePlayerStore()

const modeIcon = computed(
  () => ({ order: '🔁', single: '🔂', shuffle: '🔀' })[player.state.mode] || '🔁'
)

const onChanging = (e) => {
  // 拖动时只更新显示，松手才 seek
  player.state.elapsed = (e.detail.value / 100) * player.state.duration
}
const onSeek = (e) => player.seekPercent(e.detail.value)

const goSearch = () => uni.navigateTo({ url: '/packageSearch/pages/search/index' })
const showList = () => {
  const n = player.state.queue.length
  uni.showToast({ title: n ? `播放列表 ${n} 首（待实现）` : '播放列表为空', icon: 'none' })
}

// 若从歌单页跳来，队列已在 store 中；否则尝试恢复本地队列
onLoad((q) => {
  if (q?.id) {
    // 单曲进入（预留）
  }
})
</script>

<style scoped>
.page {
  min-height: 100vh;
  background: linear-gradient(180deg, #3a1f2a 0%, #1a1016 45%, #121212 100%);
  padding: 0 32rpx;
  display: flex;
  flex-direction: column;
}

.search {
  font-size: 36rpx;
}

.cover-wrap {
  margin-top: 40rpx;
  display: flex;
  justify-content: center;
}

.cover {
  width: 480rpx;
  height: 480rpx;
  border-radius: 50%;
  background: linear-gradient(145deg, #4a2636, #241420);
  display: flex;
  align-items: center;
  justify-content: center;
  animation: spin 24s linear infinite;
  box-shadow: 0 20rpx 60rpx rgba(0, 0, 0, 0.5);
}

.cover.paused {
  animation-play-state: paused;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.cover-text {
  width: 70%;
  text-align: center;
  font-size: 30rpx;
  color: rgba(255, 255, 255, 0.75);
}

.info {
  margin-top: 44rpx;
  text-align: center;
}

.song {
  display: block;
  font-size: 38rpx;
  color: #fff;
  font-weight: 600;
}

.artist {
  display: block;
  margin-top: 10rpx;
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.6);
}

.lyric {
  margin-top: 40rpx;
  text-align: center;
  min-height: 150rpx;
}

.line {
  display: block;
  font-size: 28rpx;
  line-height: 2;
}

.line.dim {
  color: rgba(255, 255, 255, 0.35);
}

.line.active {
  color: #fff;
  font-size: 32rpx;
  font-weight: 600;
}

.progress-row {
  display: flex;
  align-items: center;
  margin-top: 20rpx;
}

.slider {
  flex: 1;
  margin: 0 16rpx;
}

.time {
  font-size: 22rpx;
  color: rgba(255, 255, 255, 0.6);
  width: 80rpx;
  text-align: center;
}

.controls {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 36rpx;
}

.btn {
  font-size: 48rpx;
  color: #fff;
}

.mode-btn {
  font-size: 34rpx;
  color: rgba(255, 255, 255, 0.7);
}

.play-btn {
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  background: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
}

.play-icon {
  font-size: 44rpx;
  color: #1a1420;
}

.bottom-space {
  height: 200rpx;
}
</style>
