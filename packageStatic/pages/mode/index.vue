<template>
  <view class="page">
    <page-header title="新鲜模式" back-url="/pages/playing/index" />

    <scroll-view scroll-y class="scroll" :show-scrollbar="false">
      <view class="grid">
        <view
          v-for="m in modes"
          :key="m.key"
          class="mode"
          @click="choose(m)"
        >
          <image class="mode-icon" :src="'/static/modes/' + m.key + '.png'" mode="aspectFit" />
          <text class="mode-name">{{ m.name }}</text>
        </view>
      </view>
    </scroll-view>
  </view>
</template>

<script setup>
import { allModes as modes } from '@/utils/modes'

const choose = (m) => {
  uni.showToast({ title: `已选择「${m.name}」`, icon: 'none' })
}
</script>

<style scoped>
.page {
  height: 100vh;
  display: flex;
  flex-direction: column;
  padding: 0 32rpx;
  background: linear-gradient(180deg, #3b2028 0%, #2a141b 55%, #1c0f14 100%);
}

.scroll {
  flex: 1;
  min-height: 0;
}

.grid {
  display: flex;
  flex-wrap: wrap;
  padding: 16rpx 0 120rpx;
}

.mode {
  width: 33.333%;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 26rpx 0;
}

.mode-icon {
  width: 64rpx;
  height: 64rpx;
}

.mode-name {
  margin-top: 14rpx;
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.8);
  white-space: nowrap;
}
</style>
