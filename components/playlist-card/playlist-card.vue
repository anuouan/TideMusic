<template>
  <view class="playlist-card" @click="$emit('click', playlist)">
    <image class="cover" :src="playlist.picUrl || playlist.coverImgUrl" mode="aspectFill" />
    <text class="name">{{ playlist.name }}</text>
    <text v-if="showCount" class="sub">播放量 {{ formatCount(playlist.playCount) }}</text>
  </view>
</template>

<script setup>
import { formatCount } from '@/utils/format'

defineProps({
  playlist: { type: Object, required: true },
  showCount: { type: Boolean, default: true }
})
defineEmits(['click'])
</script>

<style scoped>
.playlist-card {
  width: 340rpx;
  margin-bottom: 28rpx;
}

.cover {
  width: 340rpx;
  height: 340rpx;
  border-radius: 16rpx;
  background: #222;
}

.name {
  display: block;
  margin-top: 12rpx;
  font-size: 26rpx;
  color: #eee;
  line-height: 1.4;
}

.sub {
  display: block;
  margin-top: 4rpx;
  font-size: 22rpx;
  color: #777;
}
</style>
