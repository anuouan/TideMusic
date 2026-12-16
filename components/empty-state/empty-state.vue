<template>
  <view class="empty-state">
    <text class="icon">{{ icon }}</text>
    <text class="text">{{ text }}</text>
    <view v-if="action" class="action" @click="$emit('action')">{{ action }}</view>
  </view>
</template>

<script setup>
defineProps({
  icon: { type: String, default: '♪' },
  text: { type: String, default: '暂无内容' },
  action: { type: String, default: '' }
})
defineEmits(['action'])
</script>

<style scoped>
.empty-state {
  padding: 140rpx 40rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.icon {
  font-size: 72rpx;
  color: #333;
}

.text {
  margin-top: 24rpx;
  font-size: 28rpx;
  color: #666;
  text-align: center;
}

.action {
  margin-top: 32rpx;
  padding: 16rpx 48rpx;
  border-radius: 40rpx;
  background: rgba(255, 255, 255, 0.1);
  font-size: 26rpx;
  color: #fff;
}
</style>
