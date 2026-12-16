<template>
  <view class="song-item" @click="$emit('click', song)">
    <text v-if="index !== undefined" class="idx">{{ String(index + 1).padStart(2, '0') }}</text>
    <view class="meta">
      <text class="name">{{ song.name }}</text>
      <text class="artist">{{ artistsText(song) }}</text>
    </view>
    <text v-if="active" class="playing">♪</text>
    <text v-else-if="duration" class="dur">{{ formatMs(duration) }}</text>
  </view>
</template>

<script setup>
import { artistsText, formatMs } from '@/utils/format'

defineProps({
  song: { type: Object, required: true },
  index: { type: Number, default: undefined },
  duration: { type: Number, default: 0 },
  active: { type: Boolean, default: false }
})
defineEmits(['click'])
</script>

<style scoped>
.song-item {
  display: flex;
  align-items: center;
  padding: 22rpx 0;
  border-bottom: 1rpx solid rgba(255, 255, 255, 0.05);
}

.idx {
  width: 64rpx;
  font-size: 24rpx;
  color: #666;
}

.meta {
  flex: 1;
  min-width: 0;
}

.name {
  display: block;
  font-size: 28rpx;
  color: #eee;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.artist {
  display: block;
  margin-top: 6rpx;
  font-size: 22rpx;
  color: #777;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.dur {
  margin-left: 20rpx;
  font-size: 22rpx;
  color: #666;
}

.playing {
  margin-left: 20rpx;
  font-size: 26rpx;
  color: #e0455a;
}
</style>
